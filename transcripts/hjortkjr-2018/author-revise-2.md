# hjortkjr-2018 · author-revise-2 · run 52090450420

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/hjortkjr-2018/verifier-2-report.md; ls -R entries/hjortkjr-2018 | head -80; ls paper questions transcripts/hjortkjr-2018; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Sun Dec 27 09:58:30 UTC 2026
# Verification report, round 2: doi:10.1111/ejn.13855, Zenodo 1158410

`docs/protocol.md` was not among my files, so I followed the request, the claims file and the attempt record. I did not re-run anything.

**Main result.** I agree with all 28 outcomes. However, much of the prose quotes a different run from the one printed in this notebook. In one place this changes what can be said: the claim that the theta n-back effect depends on excluding subject 6 is not supported by the printed numbers.

## 1. Outcomes and assumptions

The record has 28 outcomes: 19 reproduced, 1 partially reproduced, 1 not reproduced and 7 blocked. **I agree with every one.** The printed outputs meet the claims-file criteria under the main reading. I found no place where the claims file misreads the paper.

Nine outcomes are marked `assumed: true`, and each states its assumption.

| Claim | Is the assumption reasonable? |
|---|---|
| theta-rises-at-trial-start, theta-no-clusters, theta-no-noise-effect | Yes. O1a is closer to the paper, and O1b gives the opposite result (cells 40, 37, 31). |
| no-2back-specific-decline-in-power-or-pupil | Yes. The paper names no test. |
| band-entrainment-above-noise-floor | Yes. The claim is about group means, and the alternative is stated. |
| delta-entrainment-decreases-nback | Yes, but fragile: 4 of 16 readings pass (cell 84). |
| theta-entrainment-decreases-nback | Marking it is reasonable, but the subject 6 explanation needs correcting (section 2B). |
[... 453 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdb2908f-be72-42f4-b399-b1082f08e008/tool-results/bohdy9lp2.txt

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
sed -n 45,430p docs/protocol.md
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
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 430,819p docs/protocol.md
```

```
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
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
  `Killed` was using too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/hjortkjr-2018/README.md; grep -rl hjortkjr --include=*.yaml --include=*.md --include=*.py . | grep -v transcripts; ls attempts 2>/dev/null | grep hjort; cat questions/hjortkjr-2018.yaml; cat tools/entry.py | head -80; ls data ~/data 2>/dev/null; nproc; free -g|head -2
```

```
# Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018) from Zenodo record 1158410

Tests the findings of [Hjortkjaer et al. (2018)](https://doi.org/10.1111/ejn.13855) on
[Zenodo 1158410](https://zenodo.org/records/1158410), which holds raw EEG and clean speech envelopes of 22 listeners who did a
1-back or 2-back task on spoken numbers in low or high noise.

| Claim | Outcome |
|---|---|
| Sensitivity (d') in the n-back task is lower in the 2-back than in the 1-back condition. | Blocked: data missing |
| Sensitivity (d') is not affected by the level of the background noise. | Blocked: data missing |
| Detection of 1-back targets stays high throughout the trial, while detection of 2-back targets declines as the trial progresses. | Blocked: data missing |
| In all conditions the pupil dilates to a peak 5 to 10 s after trial onset and then gradually decreases for the rest of the trial. | Blocked: data missing |
| Mean and peak pupil dilation are larger in the 2-back than in the 1-back task. | Blocked: data missing |
| The level of the background noise has no significant effect on mean or peak pupil dilation. | Blocked: data missing |
| Posterior alpha power (8-13 Hz, electrode Oz) is lower in the 2-back than in the 1-back task. | Reproduced |
| The decrease in alpha power with n-back level covers a widespread cluster of posterior and central electrodes. | Reproduced |
| Frontal theta power (4-7 Hz, electrode AFz) is higher in the 2-back than in the 1-back task. | Reproduced |
| Frontal theta power rises at the start of the trial and stays high for the rest of it. | Reproduced, on an assumption |
| Across all electrodes, trial-averaged theta power shows no significant cluster. | Reproduced, on an assumption |
| The level of the background noise has no significant effect on alpha power at Oz. | Reproduced |
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/hjortkjr-2018 executed 2>&1; cat executed/hjortkjr-2018/.clean-run.json; lscpu | grep Model; cat attempts/hjortkjr-2018-01.yaml
```

```
<persisted-output>
Output too large (61KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdb2908f-be72-42f4-b399-b1082f08e008/tool-results/bvnm24dhn.txt

Preview (first 2KB):
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 27 09:58 .
drwxr-xr-x 21 runner runner 4096 Dec 27 09:58 ..
drwxr-xr-x  3 runner runner 4096 Dec 27 09:35 hjortkjr-2018

executed/hjortkjr-2018:
total 1832
drwxr-xr-x 3 runner runner    4096 Dec 27 09:35 .
drwxr-xr-x 3 runner runner    4096 Dec 27 09:58 ..
-rw-r--r-- 1 runner runner     320 Dec 27 09:35 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 27 09:21 .venv
-rw-r--r-- 1 runner runner 1852342 Dec 27 09:35 reproduce_hjortkjr_2018.ipynb
-rw-r--r-- 1 runner runner     174 Dec 27 09:35 result.json
{
 "entry": "hjortkjr-2018",
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/hjortkjr-2018/nback.py entries/hjortkjr-2018/entry.yaml
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdb2908f-be72-42f4-b399-b1082f08e008/tool-results/bvh6dcljz.txt

Preview (first 2KB):
"""Loading, cleaning and measures for Zenodo record 1158410 (Hjortkjaer et al. 2018).

DATA.zip holds one MATLAB file per subject: 40 trials of 70 channels at 128 Hz (64 scalp, two
mastoids, three EOG, one speech envelope), raw except for the resampling. `load_all` streams the
zip once, checks its MD5, and reduces each subject in a worker process to what the claims need:
band power in 5 s windows, and the sums of products from which any TRF is fitted and scored.

Where each parameter comes from. "M" and "O" numbers are those of claims/hjortkjr-2018.yaml.

From the paper (EEG data pre-processing, and M1 to M9 of the claims file)
- HP_HZ, ICA_HP_HZ, BANDS, the 5 s windows with 0.5 s steps, LAGS (0 to 51 samples), LAMBDA, the
  electrodes FRONTAL, the 100 to 300 ms peak window, the 40 mm neighbourhood, P < 0.01.
- One subject re-referenced to the mean of the scalp electrodes for noisy mastoids.
- PENALTY: FindTRF.m of the toolbox the Methods link (telluride-decoding-toolbox, commit
  4d64f96b), 'Ridge' with its default order 1: tridiagonal 2, -1 with 1 at the two corners.

[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/hjortkjr-2018/author-revise-1-report.md transcripts/hjortkjr-2018/verifier-1-report.md | cut -c1-1500; git status --short|head
```

```
The round 1 revision of `hjortkjr-2018-01` is finished, and no outcome changed. The verifier agreed with all 28: 19 reproduced, 1 partially reproduced, 1 not reproduced and 7 blocked. The final clean run took about 20 minutes, `entry.py check` gives 0 errors, and the conclusions match the new numbers. Nothing is committed.

## Outcomes
- **One new assumption mark:** `theta-entrainment-decreases-nback` stays reproduced (p = 0.017, all 16 readings) but now rests on an assumption. It depends on which three subjects are excluded: p = 0.10 with all 22 kept, and 0.050 with only subject 6 put back.
- **Not robust:** the delta n-back effect (p = 0.040) and the theta noise effect (p = 0.043) are now described this way in the notebook, record and README. Leaving out one subject keeps p below 0.05 in only 8 and 7 of 19 cases.

## Corrected
- **Theta before the trial (B4):** the "window before the noise" label was wrong. The high value there comes from the first 0.5 s of the file, not from the noise.
- **The 0.821 trial pair (B11):** these are two different trials of subject 22 (22 and 23) that share a transient at the start of the file. In 16 of 22 subjects the first sample of a trial is off, which I added as a minor finding.
- **Noise floor (B2, B7):** the floor for joined trials is now built from joined trials, and no verdict changed. The notebook says that the borderline comparison for alpha decides nothing.
- **Speech lists and noise (B5):** the text no longer suggests that the list-level test separates the two.
- **Missing readings (B8):** the whole-epoch divisor is now run for the 2-back decline. The variant using the files' own time 0 is added for four claims.

## Added
- **Cleaning:** removed components with maps and spectra, before-and-after traces, and the reason for each bad channel and rejected trial. The "muscle" rule also removed mains noise in subjects 3, 13 and 20.
- **Penalty sweep:** 2^12 is on the accuracy plateau for both penalties, so it does not show whic
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,420p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdb2908f-be72-42f4-b399-b1082f08e008/tool-results/bvnm24dhn.txt | head -c 29000
```

```
schema_version: 3
id: hjortkjr-2018-01
datasets:
  - archive: zenodo
    id: '1158410'
    version: '1158410'
    doi: 10.5281/zenodo.1158410
    relation: primary
paper: doi:10.1111/ejn.13855
date: 2026-12-27
entry: hjortkjr-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,2000p attempts/hjortkjr-2018-01.yaml | tail -c +28500 | head -c 29500
```

```
here they apply (derivative penalty, joined trials, r averaged over
        trials). The other readings were run.
      - Two of the 20 lists end 44.1 and 44.9 s after speech onset, so their trials stop short of 45 s.
  - claim: broadband-entrainment-decreases-noise
    outcome: reproduced
    notebook: reproduce_hjortkjr_2018.ipynb
    output: claim:broadband-entrainment-decreases-noise
    notes: Broadband r is lower in high noise, by 0.0153 (F(1, 18) = 12.38, p = 0.0025, 14 of 19 subjects),
      in all 16 readings. With the lists as the unit the difference is 0.0177 (p = 0.0001), so it is consistent
      across lists. No list was heard at both levels, so the data cannot separate an effect of the noise
      from one of what the lists contain.
    deviations:
      - O1. The paper cleaned by eye and lists nothing it removed (EEG data pre-processing, paragraph
        2). Automatic rules stand in for the eye, with thresholds set on the paper's counts before any
        claim was tested. They give 2.3 bad channels, 4.4 components and 7.2 rejected trials per subject
        and leave 19 subjects (paper 2.4, 4.2, 7.6 and 19). Trials with under 25% of targets detected
        could not be removed, as there are no button presses. The muscle rule also takes out mains noise
        in subjects 3, 13 and 20.
      - Speech onset is taken as the onset of the envelope, 1.51 s after time 0 of the files, following
        'epoched from 5 s before the onset of the speech stimulus to 45 s after the speech onset' (EEG
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 28,330p entries/hjortkjr-2018/nback.py
```

**Agent calls Bash**

```bash
sed -n 330,900p entries/hjortkjr-2018/nback.py; cat entries/hjortkjr-2018/entry.yaml entries/hjortkjr-2018/requirements.in
```

```
- REJECT_UV: a trial is rejected when any cleaned scalp channel exceeds this absolute value between
  0 and 45 s of speech. Target, 7.6 +/- 4.2 trials per subject and three subjects over 50% in a
  condition. The paper's rule on detected targets cannot be applied (no button presses).

Assumption on the clock: speech starts at SPEECH_ON samples (1.508 s on the files' clock), where the
envelope starts in every trial. The files' own time 0 is the noise onset. Both are run.

Standard choices that the paper does not give
- FIR filters: Hamming windowed sinc, zero phase, odd reflection at the trial's ends. Order 422 (3.3
  s, transition 1 Hz, at least three cycles of the lowest frequency) for every band; order 844 for
  the 0.5 Hz high-pass.
- ICA: Picard with ortho=False and extended=False, which maximises the likelihood of logistic
  infomax, from an identity start (no random draw), fitted on every second sample.
- Electrode positions: MNE's biosemi64 template (sphere of 95 mm).
"""

from __future__ import annotations

import functools
import hashlib
[... 283 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
sed -n 330,900p entries/hjortkjr-2018/nback.py; cat entries/hjortkjr-2018/entry.yaml entries/hjortkjr-2018/requirements.in; ls executed/hjortkjr-2018/.venv/bin | head -30
```

```
if k + 4 < len(todo):
                q.append(net.submit(_fetch, todo[k + 4][0].header_offset, todo[k + 4][1]))
            md5.update(raw)
            while len(running) >= workers + 1:
                fin, running = wait(running, return_when=FIRST_COMPLETED)
                done += [r.result() for r in fin]
            running.add(cpu.submit(reduce_subject, raw, i.CRC, i.filename))
            del raw
        done += [r.result() for r in running]
    digest = md5.hexdigest() if subjects is None else None
    if digest is not None and digest != MD5:
        raise ValueError(f"MD5 {digest} differs from the record's {MD5}")
    return sorted(done, key=lambda s: s["subject"]), digest


# ---------------------------------------------------------------- which trials are kept
def keep_mask(s, clean="a", thr=REJECT_UV):
    """Trials kept: all of them under O1(b)."""
    return s["peak_uv"]["a"] <= thr if clean == "a" else np.ones(40, bool)

[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
o=open(sys.argv[2],'w')
for i,c in enumerate(nb.cells):
    o.write(f"\n=== {i} {c.cell_type} {c.metadata.get('tags','')}\n{c.source}\n")
    if c.cell_type=='code':
        o.write("--- OUT\n")
        for x in c.get('outputs',[]):
            t=x.get('text') or x.get('data',{}).get('text/plain','')
            o.write(t)
E
python3 $TMPDIR/dump.py executed/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb $TMPDIR/old.txt; python3 - <<E
import nbformat
a=nbformat.read("executed/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb",4);b=nbformat.read("entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb",4)
print(len(a.cells),len(b.cells),[i for i,(x,y) in enumerate(zip(a.cells,b.cells)) if x.source!=y.source])
E
wc $TMPDIR/old.txt; head -c 29000 $TMPDIR/old.txt
```

```
98 98 []
  2160  22095 155989 /tmp/claude-1001/old.txt

=== 0 markdown 
# Reproducing Hjortkjaer et al. (2018) from Zenodo record 1158410

**Paper.** Hjortkjaer J, Marcher-Rorsted J, Fuglsang SA, Dau T (2018). Cortical oscillations and entrainment in speech
processing during working memory load. *European Journal of Neuroscience*.
[doi:10.1111/ejn.13855](https://doi.org/10.1111/ejn.13855). The claims file was written from the full text in Europe PMC
(PMC7155003) and the published peer review file, whose author responses give details of the methods ("Response" below).

**Dataset.** [Zenodo 1158410](https://zenodo.org/records/1158410), doi:10.5281/zenodo.1158410, record 1158410. It is the
record the paper names and the only version of the deposit. It holds one file, `DATA.zip` (3.2 GB, MD5
0cef9e94fb5f6deec8ee5fec8ca54187), with one MATLAB file per subject. The zip is streamed in full and its MD5 checked.

**What it holds.** For 22 subjects, 40 trials each of raw EEG (64 scalp channels, mastoids, EOG) and the envelope of the
clean speech, at 128 Hz, with a condition code. There are no button presses, pupil sizes, noise or noisy speech.

**Readings.** The claims file lists the details the paper leaves open as O1 to O7, with the readings it allows. Every
reading is run. The main reading is (a) of each. Under O1 that is automatic cleaning in place of the cleaning by eye.
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/old.txt | head -c 29500
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/old.txt | head -c 29500
```

```
), contours=0, sensors=False)
        ax[2 * n, m].set_title(f"S{s['subject']} c{i + 1} {'ocular' if q['ocular'][i] else 'muscle'}", fontsize=8)
        b = ax[2 * n + 1, m]
        b.axis("on")
        f = (q["f"] >= 1) & (q["f"] <= 60)
        b.semilogy(q["f"][f], q["psd"][i, f], color=BLUE if q["ocular"][i] else ORANGE, lw=1.2)
        b.set_yticks([], minor=True)
        b.set_yticks([])
        b.tick_params(labelsize=7)
        b.set_xlabel("Hz", fontsize=7)
fig.suptitle("Removed components: map (own scale) and power spectrum, 1-60 Hz (log, own scale)", fontsize=10)
plt.show()
--- OUT
Removed components. r: largest |r| with an EOG channel (ocular above 0.25). ratio: power density at 20-60 Hz over 2-20 Hz (muscle above 2). share: % of the variance of the 64 channels. top: electrodes with the largest weights
subject 4 (included)
 component   kind    r  ratio  share             top
         4 ocular 0.79   0.08    9.4 Fp2 Fp1 AF8 Fpz
         7 muscle 0.04   2.55    0.6  T8 FC6 FT8 TP8
        10 muscle 0.01   3.39    0.4   FC3 FC5 C3 F5
        15 muscle 0.03   2.83    0.5  FC4 FC6 FC2 C4
[... 426 more lines not kept]
```

```
", sum_t=round(c["sum_t"], 1), P=round(c["p"], 4), electrodes=len(e), posterior=len(e & POST), central=len(e & CENT)))
    v = effect_of(POWER[name, str(P_VAR[0])])
    c = (nb.cluster_test(v, ADJ["40 mm"], np.random.default_rng(seed)) or [dict(sum_t=np.nan, p=1.0, electrodes=[])])[0]
    e = {LAB[i] for i in c["electrodes"]}
    rows.append(dict(reading=lab_p(P_VAR[0]), neighbours="40 mm", sided="two", sum_t=round(c["sum_t"], 1), P=round(c["p"], 4), electrodes=len(e), posterior=len(e & POST), central=len(e & CENT)))
    return pd.DataFrame(rows)


sd = seeds("alpha-nback-cluster")
main = [nb.cluster_test(NB(POWER["alpha", str(P_READ[0])]), ADJ["40 mm"], np.random.default_rng(q)) for q in sd]
c = main[0][0]
print(f"main reading: {len(main[0])} cluster(s); sum of t {c['sum_t']:.1f}, P = {c['p']:.4f}, {len(c['electrodes'])} electrodes:", " ".join(LAB[i] for i in c["electrodes"]))
print("P under the five seeds:", [round(float(m[0]["p"]), 4) for m in main])
print(cluster_rows(NB, "alpha", sd[0]).to_string(index=False))
v = NB(POWER["alpha", str(P_READ[0])])
tt = stats.ttest_1samp(v, 0).statistic
fig, ax = plt.subplots(1, 2, figsize=(8, 3.4))
for a, (band, vals) in zip(ax, (("alpha", tt), ("theta", stats.ttest_1samp(NB(POWER["theta", str(P_READ[0])]), 0).statistic))):
    m = np.isin(np.arange(64), c["electrodes"]) if band == "alpha" else None
    im, _ = mne.viz.plot_topomap(vals, info, axes=a, show=False, cmap="RdBu_r", vlim=(-6, 6), mask=m, contours=0)
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/old.txt | head -c 29500
```

**Agent calls Bash**

```bash
tail -c +117501 $TMPDIR/old.txt | head -c 29500; tail -45 attempts/hjortkjr-2018-01.yaml
```

```
Figure size 990x324 with 2 Axes>
=== 49 code ['lambda-sweep']
EXPO = list(range(0, 25, 2))
rows, SWEEP = [], {}
for o4 in "ab":
    for e in EXPO:
        v = nb.entrain_table(A, o4=o4, lam=2.0 ** e)[..., FR].mean(-1)
        SWEEP[o4, e] = v
        b, d, th = (v[:, :, nb.BN.index(x)] for x in ("broad", "delta", "theta"))
        rows.append(dict(penalty="derivative" if o4 == "a" else "identity", log2_lambda=e, broad=b.mean().round(4), delta=d.mean().round(4), theta=th.mean().round(4),
                         p_delta_nback=round(nb.anova2x2(d)["nback"]["p"], 3), p_theta_noise=round(nb.anova2x2(th)["noise"]["p"], 3), p_broad_interaction=round(nb.anova2x2(b)["inter"]["p"], 2)))
t = pd.DataFrame(rows)
print("group-mean leave-one-out accuracy at the 12 electrodes, by lambda (paper: 2^12)")
print(t.to_string(index=False))
for name, g in t.groupby("penalty", sort=False):
    best = g.loc[g.broad.idxmax()]
    flat = g.log2_lambda[g.broad >= 0.98 * best.broad]
    at12 = g.broad[g.log2_lambda == 12].iloc[0]
    print(f"{name}: best broadband r {best.broad} at 2^{int(best.log2_lambda)}; at 2^12 {at12} ({100 * at12 / best.broad:.1f}% of it); within 2% of the best from 2^{flat.min()} to 2^{flat.max()}")
fig, ax = plt.subplots(figsize=(6, 3.4), layout="constrained")
[... 393 more lines not kept]
```

```
<persisted-output>
Output too large (31.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdb2908f-be72-42f4-b399-b1082f08e008/tool-results/b8z2dc3rg.txt

Preview (first 2KB):
a O5a O6a reject>80uV 14 -0.0016 0.08 0.79 -0.07  False
O1a O4a O5a O6a reject>100uV 21  0.0033 0.53 0.48  0.16  False
readings where the claimed effect is found: 0 of 16
low minus high noise: 1-back 0.0165 (p = 0.001), 2-back 0.0141 (p = 0.019); difference 0.0023, 95% CI -0.0078 to 0.0124

=== 76 markdown 
**Result: not reproduced.** There is no interaction: F(1, 18) = 0.24, p = 0.63, and none of the 16 readings has p < 0.05. The noise effect is 0.0165 in 1-back and 0.0142 in 2-back; the difference, 0.0023, has the claimed sign and a 95% interval of -0.0077 to 0.0124.

=== 77 markdown 
### band-entrainment-above-noise-floor

Claim: Prediction accuracy is above the noise floor in the delta and theta bands but not in the alpha band.

Paper (Results, Influence of WM load on speech envelope entrainment, paragraph 3; Figure 4E): "The prediction correlations were only above the noise floor in the delta and theta band, but not in the alpha band"

=== 78 code ['claim:band-entrainment-above-noise-floor']
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdb2908f-be72-42f4-b399-b1082f08e008/tool-results/b8z2dc3rg.txt; tail -c +1500 $F | head -c 29000
```

```
ile(x, 97.5, axis=0)
    out = {}
    for name, mean4, each in (("O7a group mean", q(null.mean((0, 2))), q(null.mean(0))), ("O7b pooled subjects", q(null.mean(2).reshape(-1, 3)), q(null.reshape(-1, 4, 3)))):
        out[name, "mean of 4"] = (r.mean((0, 1)), mean4, r.mean((0, 1)) > mean4)
        out[name, "each"] = (r.mean(0).min(0), each.max(0), (r.mean(0) > each).sum(0))
    return out


def joined(fl, rng, n, o4, o5):
    """The same shape as draw, for O6b: one r over the joined held-out trials."""
    return np.stack([f.joined(rng, n, o4, o5) for f in fl])[..., bi]


def verdict(above, each):
    a = [x == 4 if each else bool(x) for x in above]
    al = above[2] > 0 if each else bool(above[2])
    return "reproduced" if a[0] and a[1] and not al else "partially" if a[0] or a[1] else "not"


N_PERM = 5000
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/old.txt; tail -c +145500 $F; tail -45 attempts/hjortkjr-2018-01.yaml; date -u
```

```
e_one_out  met_of_19 p_all_22     any_three_out  met_pct
             alpha-oz-decreases-2back  0.0037    0.001 to 0.0079         19   0.0028  0.00011 to 0.024    100.0
                alpha-no-noise-effect    0.42       0.24 to 0.71         19     0.91         0.16 to 1    100.0
            theta-afz-increases-2back   0.004  0.00054 to 0.0085         19   0.0018  2.8e-05 to 0.016    100.0
                theta-no-noise-effect    0.96          0.58 to 1         19     0.78        0.088 to 1    100.0
               trf-peak-latency-noise   0.015   8.2e-06 to 0.031         19   0.0069  3.2e-07 to 0.049    100.0
             trf-peak-amplitude-noise 0.00037 8.1e-05 to 0.00088         19  0.00051 3.6e-05 to 0.0053    100.0
  trf-peak-no-nback-effect, amplitude    0.27       0.12 to 0.48         19     0.29     0.025 to 0.99     99.5
    trf-peak-no-nback-effect, latency    0.59       0.36 to 0.91         19     0.73         0.17 to 1    100.0
broadband-entrainment-decreases-nback 0.00083  0.00037 to 0.0019         19    0.016    0.0004 to 0.11     81.8
broadband-entrainment-decreases-noise  0.0025  0.00058 to 0.0055         19   0.0078  2.4e-05 to 0.056     98.8
    broadband-entrainment-interaction    0.64       0.42 to 0.98          0      0.3        0.031 to 1      0.6
    delta-entrainment-decreases-noise  0.0012  0.00016 to 0.0027         19    0.001 1.1e-05 to 0.0098    100.0
    delta-entrainment-decreases-nback   0.039    0.0028 to 0.075          8    0.092    0.0003 to 0.37     20.1
    theta-entrainment-decreases-noise   0.044     0.018 to 0.088          7    0.033      0.002 to 0.2     49.0
    theta-entrainment-decreases-nback   0.016    0.0063 to 0.033         19    0.094    0.0094 to 0.52     11.0

p when subjects who fail the 50% rule are put back:
  put_back  n  broadband-nback  delta-nback  theta-noise  theta-nback
      none 19            0.001        0.039        0.044        0.016
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys,os,time
sys.path.insert(0,'entries/hjortkjr-2018')
import numpy as np, nback as nb, threadpoolctl
if __name__=="__main__":
    t=time.time()
    S,_=nb.load_all(subjects=[5,14,19,22])
    print(os.environ.get("OPENBLAS_CORETYPE"),[(x['internal_api'],x.get('architecture'),x['num_threads']) for x in threadpoolctl.threadpool_info()])
    fr=[S[0]['labels'].index(c) for c in nb.FRONTAL]
    v=nb.entrain_table(S)[...,fr].mean(-1)
    p=nb.power_table(S,'theta')[:,:,S[0]['labels'].index('AFz')]
    for i,s in enumerate(S): print(s['subject'],s['ica_iter'],int((~nb.keep_mask(s)).sum()),s['n_eog'],s['n_muscle'],v[i].mean(0).round(8),p[i].round(7))
    print(time.time()-t)
E
P=executed/hjortkjr-2018/.venv/bin/python
grep -o 'avx[0-9a-z_]*' /proc/cpuinfo | sort | uniq -c
$P $TMPDIR/t.py; OPENBLAS_CORETYPE=Haswell $P $TMPDIR/t.py; OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR" $P $TMPDIR/t.py
```

```
Exit code 1
      4 avx
      4 avx2
      4 avx512_bf16
      4 avx512_bitalg
      4 avx512_vbmi2
      4 avx512_vnni
      4 avx512_vpopcntdq
      4 avx512bw
      4 avx512cd
      4 avx512dq
      4 avx512f
      4 avx512ifma
      4 avx512vbmi
      4 avx512vl
None [('openblas', 'SkylakeX', 4), ('openblas', 'SkylakeX', 4)]
5 202 13 2 0 [0.10152025 0.10709767 0.06484437 0.03911394] [0.9079425 1.0405602 0.9179637 1.1218142]
14 189 15 2 1 [0.10450517 0.08832889 0.09227159 0.02803344] [1.0286026 1.0326378 1.0052912 0.9396427]
19 88 13 1 8 [ 0.0424054   0.0660143   0.02336549 -0.01618473] [0.9119294 1.1010625 0.8616826 1.0785469]
22 231 3 3 2 [0.05180055 0.0535007  0.07625998 0.02015598] [1.0142206 1.0618615 0.9329836 0.9966049]
[... 21 more lines not kept]
```

**Agent**

The pinned setting crashed the worker processes. I'll reproduce that on one cached subject, without the pool or the download, so each check is short.

**Agent calls Bash**

```bash
cat > $TMPDIR/get.py <<'E'
import sys,pickle,os
sys.path.insert(0,'entries/hjortkjr-2018')
import nback as nb
from concurrent.futures import ThreadPoolExecutor
m=[(i,e) for i,e in nb.members() if int(i.filename[5:7]) in (5,19)]
def g(x):
    i,e=x; r=nb._fetch(i.header_offset,e); pickle.dump((r,i.CRC,i.filename),open(os.environ['TMPDIR']+f"/raw{int(i.filename[5:7])}.pkl",'wb'))
list(ThreadPoolExecutor(2).map(g,m))
E
cat > $TMPDIR/one.py <<'E'
import sys,os,time,pickle,faulthandler,resource,hashlib
faulthandler.enable()
sys.path.insert(0,'entries/hjortkjr-2018')
import numpy as np, nback as nb, threadpoolctl
t=time.time(); n=sys.argv[1]
s=nb.reduce_subject(*pickle.load(open(os.environ['TMPDIR']+f"/raw{n}.pkl",'rb')))
fr=[s['labels'].index(c) for c in nb.FRONTAL]
v=nb.entrain_table([s])[...,fr].mean(-1)[0]
p=nb.power_table([s],'theta')[0,:,s['labels'].index('AFz')]
print(sys.argv[2],n,[x.get('architecture') for x in threadpoolctl.threadpool_info()],'iter',s['ica_iter'],int((~nb.keep_mask(s)).sum()),s['n_eog'],s['n_muscle'],v.mean(0).round(9),p.round(8),'peaks',hashlib.md5(s['peak_uv']['a'].tobytes()).hexdigest()[:8],round(time.time()-t),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'MB')
E
P=executed/hjortkjr-2018/.venv/bin/python; export OMP_NUM_THREADS=1
time $P $TMPDIR/get.py; free -m | head -2; ls -la $TMPDIR/*.pkl
(timeout 170 $P $TMPDIR/one.py 5 native 2>&1 | tail -15) &
(OPENBLAS_CORETYPE=Haswell timeout 170 $P $TMPDIR/one.py 5 haswell 2>&1 | tail -15) &
(OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR" timeout 170 $P $TMPDIR/one.py 5 haswell+npy 2>&1 | tail -15) &
wait; date -u
```

```
real	2m24.765s
user	0m1.643s
sys	0m0.715s
               total        used        free      shared  buff/cache   available
Mem:           15983        1182        6912          52        8285       14800
-rw-r--r-- 1 runner runner 147256630 Dec 27 10:07 /tmp/claude-1001/raw19.pkl
-rw-r--r-- 1 runner runner 146915466 Dec 27 10:08 /tmp/claude-1001/raw5.pkl
Fatal Python error: Segmentation fault

Current thread 0x00007f9e461debc0 (most recent call first):
  File "executed/hjortkjr-2018/.venv/lib/python3.13/site-packages/picard/_core_picard.py", line 90 in core_picard
  File "executed/hjortkjr-2018/.venv/lib/python3.13/site-packages/picard/solver.py", line 214 in picard
  File "entries/hjortkjr-2018/nback.py", line 144 in ica_clean
  File "entries/hjortkjr-2018/nback.py", line 236 in _reduce_subject
  File "entries/hjortkjr-2018/nback.py", line 195 in reduce_subject
  File "/tmp/claude-1001/one.py", line 6 in <module>
Fatal Python error: Segmentation fault

Current thread 0x00007f3a6afdcbc0 (most recent call first):
  File "executed/hjortkjr-2018/.venv/lib/python3.13/site-packages/picard/_core_picard.py", line 90 in core_picard
[... 7 more lines not kept]
```

**Agent**

The crash is inside OpenBLAS's Haswell kernel, called from the ICA code. I'll check the other kernels on both cached subjects.

**Agent calls Bash**

```bash
P=executed/hjortkjr-2018/.venv/bin/python; export OMP_NUM_THREADS=1
sed -n 80,95p executed/hjortkjr-2018/.venv/lib/python3.13/site-packages/picard/_core_picard.py
for c in Zen Sandybridge Nehalem Prescott; do (OPENBLAS_CORETYPE=$c timeout 170 $P $TMPDIR/one.py 5 $c 2>&1 | tail -3) & done; wait
$P -m pip list 2>/dev/null | grep -i -E "numpy|scipy|numexpr|picard"; grep -iE "^(numpy|scipy|numexpr|python-picard)=" entries/hjortkjr-2018/requirements.lock.txt
```

```
sign_change = False
    gradient_norm = 1.
    if extended:
        if covariance is None:  # Need this for extended
            covariance = X.dot(X.T) / T
        C = covariance.copy()
    for n in range(max_iter):
        # Compute the score function
        psiY, psidY = density.score_and_der(Y)
        # Compute the relative gradient and the Hessian off-diagonal
        G = np.inner(psiY, Y) / T
        del psiY
        # Compute the kurtosis and update the gradient accordingly
        if extended:
            K = np.mean(psidY, axis=1) * np.diag(C)
            K -= np.diag(G)
  File "entries/hjortkjr-2018/nback.py", line 236 in _reduce_subject
  File "entries/hjortkjr-2018/nback.py", line 195 in reduce_subject
  File "/tmp/claude-1001/one.py", line 6 in <module>
Nehalem 5 ['Nehalem', None, 'Nehalem'] iter 242 13 2 0 [0.10132801 0.10670306 0.06500298 0.03907248] [0.90843437 1.04045787 0.91701324 1.12223928] peaks dc93b987 103 s 1472 MB
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
P=executed/hjortkjr-2018/.venv/bin/python; export OMP_NUM_THREADS=1
$P - <<'E'
import numpy as np
from numpy._core._multiarray_umath import __cpu_features__ as f, __cpu_dispatch__ as d, __cpu_baseline__ as b
print('baseline',b,'dispatch',d,[k for k in d if f[k]])
E
N="X86_V4 AVX512_ICL AVX512_SPR"
(OPENBLAS_CORETYPE=Sandybridge NPY_DISABLE_CPU_FEATURES="$N" timeout 200 $P $TMPDIR/one.py 5 pin 2>&1 | tail -3) &
(GLIBC_TUNABLES=glibc.cpu.hwcaps=-AVX512F,-AVX512VL,-AVX512BW,-AVX512DQ,-AVX512CD OPENBLAS_CORETYPE=Sandybridge NPY_DISABLE_CPU_FEATURES="$N" timeout 200 $P $TMPDIR/one.py 5 pin+oldlibc 2>&1 | tail -3) &
(OPENBLAS_CORETYPE=Sandybridge NPY_DISABLE_CPU_FEATURES="$N" timeout 200 $P $TMPDIR/one.py 19 pin 2>&1 | tail -3) &
(timeout 200 $P $TMPDIR/one.py 19 native 2>&1 | tail -3) &
wait
```

**Agent calls Bash**

```bash
grep -n "def cmd_run\|def run\|environ\|env=" tools/entry.py | head -20; python3 - <<'E'
import re
s=open('entries/hjortkjr-2018/README.md').read()
E
ls schemas; grep -n -A60 '"verifications"' schemas/attempt*.json | head -110; ls questions | grep hjort; ls claims | grep hjort; cat .github/workflows/attempt.yml | grep -n "runs-on"
```

```
baseline ['X86_V2'] dispatch ['X86_V3', 'X86_V4', 'AVX512_ICL', 'AVX512_SPR'] ['X86_V3', 'X86_V4', 'AVX512_ICL']
native 19 ['SkylakeX', None, 'SkylakeX'] iter 88 13 1 8 [ 0.0424054   0.0660143   0.02336549 -0.01618473] [0.9119294  1.10106245 0.86168257 1.07854693] peaks 186d5d1e 44 s 1486 MB
pin 19 ['Sandybridge', 'Sandybridge', None] iter 88 13 1 8 [ 0.0424054   0.0660143   0.02336549 -0.01618473] [0.9119294  1.10106245 0.86168257 1.07854693] peaks 42b5db71 62 s 1487 MB
pin+oldlibc 5 ['Sandybridge', 'Sandybridge', None] iter 252 13 2 0 [0.10132776 0.10670267 0.06500312 0.03907238] [0.90843514 1.04045733 0.9170129  1.12223934] peaks dd023b4b 125 s 1471 MB
pin 5 [None, 'Sandybridge', 'Sandybridge'] iter 252 13 2 0 [0.10132776 0.10670267 0.06500312 0.03907238] [0.90843514 1.04045733 0.9170129  1.12223934] peaks dd023b4b 126 s 1471 MB
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
25:`run` builds a fresh virtual environment from the lock file and executes each
26:notebook through a Jupyter kernel installed in that environment, in the entry
478:    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
647:    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
655:            print(f"error: could not build the environment ({' '.join(cmd[:3])})", file=sys.stderr)
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A14 "O4\|O5\b\|O5 " claims/hjortkjr-2018.yaml | head -150
```

```
92:# O4 Penalty. "A quadratic penalty term" with lambda = 2^12 can be (a) the first-derivative
93-#    penalty, which FindTRF.m applies when 'Ridge' is given one number and which it attributes to
94-#    Lalor et al. 2006, or (b) the identity (ordinary ridge), which it applies with order 0. In
95-#    both the code adds lambda times the penalty matrix to X'X, not divided by the samples.
96:# O5 Joining trials. The training trials can be (a) concatenated for one fit or (b) fitted one by
97-#    one and the TRFs averaged, as the toolbox's demonstration does. Lambda weighs more in (b).
98-#    The Methods do not say over which samples EEG and envelope are standardized. FindTRF.m does it
99-#    over the data of each call, so over the joined trials in (a) and per trial in (b).
100-# O6 Averaging r. Pearson's r can be (a) computed per held-out trial and averaged or (b) computed
101-#    once over all held-out predictions joined. The toolbox's demonstration does (a).
102-# O7 Noise floor. The number of permutations is not given, nor the level at which the chance
103-#    distribution is formed. Readings: (a) the distribution of the group mean r under
104-#    permutation; (b) the pooled distribution of the subjects' r. "Nonmatching" means the envelope
105-#    of another list; the same list occurs under both n-back levels and does not count as
106-#    nonmatching.
107-# Standard choices, not in the paper and said to be such: FIR order (at least three cycles of the
108-# lowest frequency, zero phase), number of permutations (at least 1000), electrode positions from
109-# the BioSemi 64 template. The TRFs use all samples from speech onset to 45 s, as the Methods state
110-# no exclusion for them.
--
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -o ".\{300\}\(quadratic\|ridge\|regulari\|penalt\|telluride\).\{400\}" paper/10.1111-ejn.13855.txt | head -20; pdftotext -v 2>&1 | head -1; pdftotext paper/*.pdf $TMPDIR/supp.txt && grep -n -i -B3 -A6 "ridge\|regulari\|penalt\|telluride\|lambda" $TMPDIR/supp.txt | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 460,560p schemas/attempt.schema.json; grep -rl "findings:" attempts/*.yaml | head -0; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/hjortkjr-2018-01.yaml'))
s=open('attempts/hjortkjr-2018-01.yaml').read()
import io
print([ (len(yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)), sum(a!=b for a,b in zip(yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True).split('\n'),s.split('\n')))) for w in (90,100,105,110)])
E
file entries/hjortkjr-2018/*.ipynb; head -c 600 entries/hjortkjr-2018/*.ipynb
```

```
}
          },
          "reviewed": {
            "description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.",
            "type": "string"
          },
          "findings": {
            "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "finding",
                "agrees"
              ],
              "properties": {
                "finding": {
                  "description": "The finding's number in this record's `findings`, from 1.",
                  "type": "integer",
[... 96 more lines not kept]
```

**Agent**

The paper cites Lalor & Foxe (2010) for its "quadratic penalty term", so the penalty choice may have a sounder basis than "the toolbox's default". I'll check what the toolbox itself says about that.

**Agent calls Bash**

```bash
curl -s -m 50 https://raw.githubusercontent.com/Neuromorphs/telluride-decoding-toolbox/4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f/FindTRF.m > $TMPDIR/FindTRF.txt; sed -n 1,75p $TMPDIR/FindTRF.txt; grep -n -i lalor $TMPDIR/FindTRF.txt; grep -n -i "lalor" paper/*.txt | cut -c1-600 | head; grep -n "peer review\|supp" claims/hjortkjr-2018.yaml | head; sed -n 60,91p claims/hjortkjr-2018.yaml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import nbformat,re
p='entries/hjortkjr-2018/nback.py'; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
sub('''- PENALTY: FindTRF.m of the toolbox the Methods link (telluride-decoding-toolbox, commit
  4d64f96b), 'Ridge' with its default order 1: tridiagonal 2, -1 with 1 at the two corners.
''','''- The form of the fit: FindTRF.m of the toolbox the Methods link (telluride-decoding-toolbox, commit
  4d64f96b), 'Ridge': lambda times the penalty matrix is added to X'X, not divided by the samples.

Assumption on the penalty (O4a, `penalty`): the first derivative, tridiagonal 2, -1 with 1 at the
two corners. The Methods say "a quadratic penalty term (Lalor & Foxe, 2010)" and give one number for
lambda. FindTRF.m refers this penalty to Lalor et al. 2006 and uses it when K is one number. It is
not the toolbox's default, which is K = [10, 0], the identity. The identity (O4b) is run beside it.
''')
sub('''- Electrode positions: MNE's biosemi64 template (sphere of 95 mm).
''','''- Electrode positions: MNE's biosemi64 template (sphere of 95 mm).
- Processor path: OpenBLAS and numpy choose their code by the processor, and the ICA then stops at a
  slightly different solution in some subjects. The path is fixed here (Sandybridge kernels, no
  AVX-512 in numpy) so that every x86-64 machine gives the same digits. It has to be set before numpy
  is first imported, so import this module first.
''')
sub('''import multiprocessing as mp
import struct
''','''import multiprocessing as mp
import os
import platform
import struct
''')
sub('''import fsspec
import numpy as np
''','''if platform.machine().lower() in ("x86_64", "amd64"):      # before numpy loads; workers inherit it
    os.environ["OPENBLAS_CORETYPE"] = "Sandybridge"
    os.environ["NPY_DISABLE_CPU_FEATURES"] = "X86_V4 AVX512_ICL AVX512_SPR"

import fsspec
import numpy as np
''')
sub('''def _reduce_subject(raw, crc, name):
    d = parse(raw, crc, name)
''','''def blas_kernels():
    """The OpenBLAS kernels in use in this process."""
    from threadpoolctl import threadpool_info
    return sorted({str(x["architecture"]) for x in threadpool_info() if x.get("internal_api") == "openblas"})


def _reduce_subject(raw, crc, name):
    d = parse(raw, crc, name)
''')
sub('''    out["n_comp"] = len(good) - noisy_mastoid
''','''    out["n_comp"] = len(good) - noisy_mastoid
    out["blas"] = blas_kernels()
''')
open(p,'w').write(s)
p='entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb'; nb=nbformat.read(p,4); C=nb.cells
def ed(i,a,b):
    assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
ed(1,'import itertools\n','import nback as nb      # first: it fixes the processor path before numpy loads\n\nimport itertools\n')
ed(1,'from scipy import stats\n\nimport nback as nb\n','from scipy import stats\n')
ed(1,'LAB = S[0]["labels"][:64]','print("OpenBLAS kernels in the workers:", sorted({k for s in S for k in s["blas"]}), "; in this process:", nb.blas_kernels())\nLAB = S[0]["labels"][:64]')
ed(7,'print("so the epochs start"','''at = np.argmin(np.abs(t))                                                   # the sample of time 0
fc = [list(d.label).index(c) for c in ("FC1", "FC2", "FCz", "Cz")]
erp = np.mean([np.asarray(x[fc], float).mean(0)[at - 64:at + 45] for x in d.trial], 0)       # raw, mean of 40 trials
print("mean EEG of FC1, FC2, FCz and Cz, peak to peak:", round(float(np.ptp(erp[:64])), 1), "in the 500 ms before time 0,", round(float(np.ptp(erp[74:])), 1), "from 80 to 350 ms after it")
print("so the epochs start"''')
ed(46,'(40, 41, 42, 123,','(40, 41, 42, 43, 123,')
ed(13,'print("excluded:"','print("ICA iterations per subject:", [s["ica_iter"] for s in S], "(limit 400)")\nprint("subjects with P2 marked bad:", sum("P2" in s["bad"] for s in S), "of", len(S))\nprint("excluded:"')
nbformat.write(nb,p)
E
cp entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb $TMPDIR/orig.ipynb
python3 $TMPDIR/edit1.py && git diff --stat
export OMP_NUM_THREADS=1; P=executed/hjortkjr-2018/.venv/bin/python
(timeout 170 $P $TMPDIR/one.py 5 module 2>&1 | tail -3) &
(cd entries/hjortkjr-2018 && ../../$P - <<'E'
import json
c=[x for x in json.load(open('reproduce_hjortkjr_2018.ipynb'))['cells'] if 'finding-time-zero' in x['metadata'].get('tags',[])][0]
exec(''.join(c['source']))
print(nb.blas_kernels())
E
) & wait; date -u
```

```
entries/hjortkjr-2018/nback.py                     | 26 ++++++++-
 .../hjortkjr-2018/reproduce_hjortkjr_2018.ipynb    | 61 ++++++++++++----------
 2 files changed, 58 insertions(+), 29 deletions(-)
module 5 ['Sandybridge', 'SkylakeX', None] iter 202 13 2 0 [0.10152025 0.10709767 0.06484437 0.03911394] [0.90794249 1.04056015 0.91796369 1.1218142 ] peaks 96e897a8 52 s 1472 MB
data.time starts at -2.0 s; speech envelope starts at {1.5078125} s in all 40 trials
mean EEG of FC1, FC2, FCz and Cz, peak to peak: 3.5 in the 500 ms before time 0, 6.0 from 80 to 350 ms after it
so the epochs start 3.51 s before the speech; the paper's start 5 s before it
['Sandybridge']
Sun Dec 27 10:16:38 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
import nbformat
p='entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb'; nb=nbformat.read(p,4); c=nb.cells[7]
a='np.asarray(x[fc], float).mean(0)[at - 64:at + 45] for x in d.trial], 0)       # raw, mean of 40 trials'
assert a in c.source
c.source=c.source.replace(a,'np.asarray(x, float)[fc].mean(0)[at - 64:at + 45] - np.asarray(x, float)[64:66].mean(0)[at - 64:at + 45] for x in d.trial], 0)      # against the mastoids, mean of 40 trials')
nbformat.write(nb,p)
E
python3 $TMPDIR/e2.py
cd entries/hjortkjr-2018 && ../../executed/hjortkjr-2018/.venv/bin/python - <<'E'
import json
c=[x for x in json.load(open('reproduce_hjortkjr_2018.ipynb'))['cells'] if 'finding-time-zero' in x['metadata'].get('tags',[])][0]
exec(''.join(c['source']))
E
cd ../..; rm -rf entries/hjortkjr-2018/__pycache__; git status --short | grep hjort; date -u
```

```
data.time starts at -2.0 s; speech envelope starts at {1.5078125} s in all 40 trials
mean EEG of FC1, FC2, FCz and Cz, peak to peak: 6.8 in the 500 ms before time 0, 20.8 from 80 to 350 ms after it
so the epochs start 3.51 s before the speech; the paper's start 5 s before it
 M entries/hjortkjr-2018/nback.py
 M entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb
Sun Dec 27 10:17:57 UTC 2026
```

**Agent**

That response is clear now (6.8 before, 20.8 after). Next is the full run. It has to stream 3.2 GB and clean 22 subjects, so I expect about 20 minutes and can't shorten it without dropping subjects.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/hjortkjr-2018 2>&1 | tail -15; date -u; python3 $TMPDIR/dump.py executed/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb $TMPDIR/new.txt; diff $TMPDIR/old.txt $TMPDIR/new.txt | grep '^[<>]' | wc -l
```

```
Sun Dec 27 10:18:02 UTC 2026
Installed kernelspec registry-hjortkjr-2018 in executed/hjortkjr-2018/.venv/share/jupyter/kernels/registry-hjortkjr-2018
0 error(s)
pass  reproduce_hjortkjr_2018.ipynb  (1072 s)
Sun Dec 27 10:36:10 UTC 2026
364
```

**Agent**

It passed in 18 minutes. Now the numbers the conclusions rest on.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "OpenBLAS kernels\|^Main reading\|^nback:\|^noise:\|^inter:\|readings where\|cluster P under\|P under\|ICA iterations\|P2 marked\|main reading:\|low minus high\|2-back minus 1-back within\|alpha minus\|smallest p\|peak to peak:\|best broadband\|individual lat\|trials rejected by\|trials left\|components removed\|excluded:\|trials rejected \|bad channels  " new.txt | grep -v "print(" | cut -c1-420
```

```
97:OpenBLAS kernels in the workers: ['Sandybridge'] ; in this process: ['Sandybridge']
266:mean EEG of FC1, FC2, FCz and Cz, peak to peak: 6.8 in the 500 ms before time 0, 20.8 from 80 to 350 ms after it
373:bad channels              2.3 +/- 2.0   2.4 +/- 1.9
374:components removed (%)    7.1 +/- 3.6   6.9 +/- 2.6
375:components removed        4.4 +/- 2.3   4.2 +/- 1.7, range 2 to 9 here, 2 to 7 in the paper
377:trials rejected           7.2 +/- 6.2   7.6 +/- 4.2
381:ICA iterations per subject: [161, 108, 136, 114, 252, 158, 257, 179, 141, 119, 282, 306, 177, 183, 239, 153, 146, 221, 88, 100, 83, 229] (limit 400)
382:subjects with P2 marked bad: 12 of 22
383:excluded: [6, 10, 13]
384:trials left per condition, mean over the included subjects: 1-back low 8.37, 2-back low 8.58, 1-back high 8.21, 2-back high 9.05
385:trials rejected by condition, ANOVA p: nback 0.02, noise 0.40, inter 0.12 (paper: no difference)
636:removed and the traces outside them change little. Subject 6 is on the edge of the 50% rule, with 4, 5, 4 and 7 trials left.
715:Main reading: O1a O2a O3ai | means (SEM): 1-back low 1.049 (0.023); 2-back low 0.932 (0.023); 1-back high 1.064 (0.022); 2-back high 0.951 (0.019)
716:nback: difference -0.1151, F(1, 18) = 11.10, p = 0.0037, dz = -0.76; subjects with a negative difference 16 of 19; Shapiro-Wilk p of the differences 0.64
737:readings where the claimed effect is found: 16 of 16
752:Main reading: O1a O2a O3ai | means (SEM): 1-back low 1.049 (0.023); 2-back low 0.932 (0.023); 1-back high 1.064 (0.022); 2-back high 0.951 (0.019)
753:noise: difference 0.0170, F(1, 18) = 0.69, p = 0.4178, dz = 0.19; subjects with a negative difference 9 of 19; Shapiro-Wilk p of the differences 0.37
774:readings where the effect is absent (p >= 0.05): 16 of 16
789:Main reading: O1a O2a O3ai | means (SEM): 1-back low 0.955 (0.026); 2-back low 1.037 (0.020); 1-back high 0.945 (0.015); 2-back high 1.049 (0.018)
790:nback: difference 0.0933, F(1, 18) = 10.88, p = 0.0040, dz =
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; diff old.txt new.txt | head -c 28000
```

```
58a59,60
> import nback as nb      # first: it fixes the processor path before numpy loads
> 
70,71d71
< import nback as nb
< 
83a84
> print("OpenBLAS kernels in the workers:", sorted({k for s in S for k in s["blas"]}), "; in this process:", nb.blas_kernels())
94c95
< streamed and reduced 22 files of Zenodo record 1158410 in 661 s
---
> streamed and reduced 22 files of Zenodo record 1158410 in 798 s
95a97
> OpenBLAS kernels in the workers: ['Sandybridge'] ; in this process: ['Sandybridge']
217c219
<        5          12.1           13.6      0.0648              10.2
---
>        5          12.2           13.6      0.0648              10.2
256a259,262
> at = np.argmin(np.abs(t))                                                   # the sample of time 0
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; diff old.txt new.txt | tail -c +28001
```

```
4.75  0.043 -0.50   True
---
>              O1a O4a O5a O6a 19 -0.0125  4.95  0.039 -0.51   True
>              O1a O4a O5a O6b 19 -0.0121  4.36  0.051 -0.48  False
>              O1a O4a O5b O6a 19 -0.0122  4.76  0.043 -0.50   True
1862,1865c1874,1877
<              O1a O4b O5a O6a 19 -0.0124  4.90   0.04 -0.51   True
<              O1a O4b O5a O6b 19 -0.0121  4.30  0.053 -0.48  False
<              O1a O4b O5b O6a 19 -0.0119  4.55  0.047 -0.49   True
<              O1a O4b O5b O6b 19 -0.0116  3.99  0.061 -0.46  False
---
>              O1a O4b O5a O6a 19 -0.0124  4.91   0.04 -0.51   True
>              O1a O4b O5a O6b 19 -0.0121  4.31  0.053 -0.48  False
>              O1a O4b O5b O6a 19 -0.0120  4.56  0.047 -0.49   True
>              O1a O4b O5b O6b 19 -0.0116  4.00  0.061 -0.46  False
1874c1886
< O1a O4a O5a O6a files' clock 19 -0.0116  4.64  0.045 -0.49   True
---
> O1a O4a O5a O6a files' clock 19 -0.0117  4.65  0.045 -0.49   True
1876c1888
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/y.py <<'E'
import yaml
class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False): return super().increase_indent(flow, False)
def dump(d,w=100): return yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=w)
E
cd $TMPDIR; python3 - <<'E'
import yaml; from y import dump
p='attempts/hjortkjr-2018-01.yaml'
s=open(p).read(); d=yaml.safe_load(s)
for w in range(96,112,1):
    o=dump(d,w); print(w,o==s,sum(a!=b for a,b in zip(o.split('\n'),s.split('\n'))))
print(repr(s[-300:])); print(d['verifications'][0].keys())
E
sed -n 1720,1730p new.txt | cut -c1-200; grep -n "p_delta\|^  identity " new.txt | head -20; awk '/every reading, 1000|Every reading, 1000/{f=1} f&&n<8{print;n++}' new.txt
```

```
96 False 815
97 False 811
98 False 791
99 False 789
100 True 0
101 False 229
102 False 737
103 False 728
104 False 783
105 False 786
106 False 783
107 False 786
108 False 775
109 False 775
110 False 774
111 False 768
'ect 6 (p = 0.050 with that subject, 0.10\n          with all 22).\n      - claim: clean-envelope-predicts-better-than-noisy\n        agrees: true\n        outcome: blocked\n        reason: Only the clean envelope is deposited. The noise differed on every trial and is absent.\n        response: No change.\n'
dict_keys(['date', 'kind', 'by', 'reviewed', 'results'])
        rows.append(dict(seed=q, floor=nm, compared=how, r=r.round(4), floor_r=fl.round(4), above=ab.tolist(), verdict=verdict(ab, how == "each")))
print("main reading of O1, O4, O5, O6. Values are delta, theta, alpha. For 'each', the lowest r and the highest floor of the four conditions, and the number of conditions above their own floor")
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'E'
import nbformat,sys
p='entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb'; nb=nbformat.read(p,4); C=nb.cells
def ed(i,*prs):
    for a,b in prs:
        assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
ed(0,('"On an assumption" is also used where the outcome depends on which\nthree subjects are excluded (see "How much the outcomes depend on the subjects").',
 '"On an assumption" is also used where the outcome depends on which\nthree subjects are excluded (see "How much the outcomes depend on the subjects") and where the paper names no test.'))
ed(23,('11.11','11.10'))
ed(29,('F(1, 18) = 10.85','F(1, 18) = 10.88'),("The F is close to the paper's 10.88; since the cleaning differs from the paper's, that is taken as chance.","The F equals the paper's 10.88 to two decimals; since the cleaning differs from the paper's, that is taken as chance."))
ed(32,('p = 0.97, difference 0.0006','p = 0.96, difference 0.0008'))
ed(38,('P = 0.020 in the main reading, at Fp1, Fpz and AFz; 0.016 to 0.022 over five seeds','P = 0.023 in the main reading, at Fpz and AFz; 0.020 to 0.025 over five seeds'))
ed(41,('(0.97 and 0.98)','(0.98 and 0.98)'))
ed(44,('-0.062 (theta','-0.061 (theta'),('-0.032 (alpha','-0.031 (alpha'))
ed(45,('''The main reading is (a) of each: the
derivative is the linked toolbox's default, a joined fit is the plain reading of TRFs "fitted separately on
the data from each subject in each of the four experimental conditions", and the toolbox's demonstration averages r over trials.''',
'''The main reading is (a) of each. None of the three is
settled by the paper.
- O4a: the Methods say "a quadratic penalty term (Lalor & Foxe, 2010)" and give one number for lambda. The linked toolbox refers its derivative
  penalty to Lalor et al. (2006) and applies it when it is given one number. It is not the toolbox's default, which is the identity (O4b).
- O5a: a joined fit is the plain reading of TRFs "fitted separately on the data from each subject in each of the four experimental
  conditions". The toolbox's demonstration speaks against it, as it averages the TRFs of single trials (O5b).
- O6a: the demonstration averages r over trials.'''))
ed(47,('ordinary ridge (lines 40 to 42 and 123), so a user who wrote the order out\ncould have used either.','ordinary ridge (lines 40 to 42 and 123), so the derivative is\nnot the default. The help text refers the derivative penalty to Lalor et al. (2006) (lines 41 to 43). The Methods cite Lalor and Foxe (2010) for theirs, which was not\nread here. A user who wrote the order out could have used either.'),
 ('It\nsupports O6a and, for the joining of trials, O5b as much as O5a. The two are run side by side below.','It\nsupports O6a, and for the joining of trials it supports O5b and not the O5a adopted here. All are run side by side below, and the conclusions say where they differ.'))
ed(59,('19.23','19.08'))
ed(62,('F(1, 18) = 1.30','F(1, 18) = 1.32'),('p = 0.027 with cleaning','p = 0.026 with cleaning'),('The outcome rests on the main reading of O4 and O5.','The outcome rests on the main reading of O4 and O5, which the paper does not settle. The toolbox\'s own default penalty and its demonstration are O4b and O5b, under which the claim would be partially reproduced.'))
ed(65,('0.0725','0.0727'),('0.0486','0.0487'))
ed(68,('0.0117 (F(1, 18) = 16.10','0.0116 (F(1, 18) = 16.08'))
ed(73,('F(1, 18) = 12.38, p = 0.0025','F(1, 18) = 12.25, p = 0.0026'),('0.0177','0.0176'))
ed(76,('F(1, 18) = 0.24, p = 0.63','F(1, 18) = 0.23, p = 0.64'),('0.0165 in 1-back','0.0164 in 1-back'),('-0.0077','-0.0078'))
ed(82,('0.0181 (F(1, 18) = 15.06, p = 0.0011','0.0180 (F(1, 18) = 14.77, p = 0.0012'))
ed(85,('0.0124 (F(1, 18) = 4.93, p = 0.040','0.0125 (F(1, 18) = 4.95, p = 0.039'),('0.052 to 0.062','0.051 to 0.061'))
ed(88,('0.0171 (F(1, 18) = 4.76, p = 0.043','0.0170 (F(1, 18) = 4.65, p = 0.045'),('p = 0.052\nto 0.070','p = 0.054\nto 0.072'),('p = 0.17','p = 0.18'),('0.017 to 0.084','0.018 to 0.088'),
 ('The outcome rests on the main reading.','The outcome rests on the main reading, joined trials (O5a) with r averaged over trials (O6a). The toolbox\'s demonstration\nsupports O6a but not O5a. With the TRFs of single trials averaged as it does (O5b), p = 0.054.'))
ed(91,('0.0130 (F(1, 18) = 6.90, p = 0.017','0.0131 (F(1, 18) = 7.02, p = 0.016'),('p = 0.10.','p = 0.094.'))
ed(94,('18.6% of the choices of three, p = 0.099','20.2% of the choices of three, p = 0.091'),('51.7%, p = 0.031','48.8%, p = 0.033'),
 ('9.5% of the choices of three, p = 0.10 with all 22. Subject 6 matters most: put back alone, p = 0.050.','11.0% of the choices of three, p = 0.094 with all 22. No single one of the three excluded\n  subjects decides it: with only subject 6, 10 or 13 put back, p = 0.046, 0.022 and 0.033. It is lost when subject 6 comes back together with subject 10 (p = 0.057) or 13 (p = 0.078), or when all three do.'),
 ('(p = 0.017), and in 76% of','(p = 0.016), and in 81.8% of'))
ed(97,('''- The ICA does not give the same digits on every machine. Between the run reviewed in round 1 and this one, the F values of the
  significant main effects differed by up to 2%, and no outcome changed.''','''- The linear-algebra library picks its code by the processor, and in some subjects the ICA then stops at a slightly different solution. This
  notebook fixes that choice (`nback.py`), so that its numbers do not depend on the machine. Earlier runs without it, not shown here,
  gave F values of the significant main effects up to 3% away and the same outcomes.
- The penalty, the joining of trials and the averaging of r are not settled by the paper (O4 to O6).'''),
 ('p = 0.040 and 0.043','p = 0.039 and 0.045'),
 ('The theta n-back effect depends on excluding subject 6.','The theta n-back effect depends on the choice of the three excluded subjects: 11.0% of the possible choices give\np < 0.05, and p = 0.094 with all 22 subjects. It holds with any one of the three put back alone.'))
nbformat.write(nb,p)
p='entries/hjortkjr-2018/README.md'; s=open(p).read()
for a,b in [('''"On an assumption" means that another reading of the paper's methods
gives a different outcome, or that the outcome depends on which three subjects are excluded, which the paper does not say.
''','''"On an assumption" means that another reading of the paper's methods
gives a different outcome, that the outcome depends on which three subjects are excluded, which the paper does not say, or that
the paper names no test for the claim (the decline specific to the 2-back task, where every reading gives the same outcome).
'''),
('n-back on delta (p = 0.040), noise on theta (p = 0.043)','n-back on delta (p = 0.039), noise on theta (p = 0.045)'),
('(p = 0.017, or 0.10 with all 22 subjects)','(p = 0.016, or 0.094 with all 22 subjects)'),
("the statistics. Other notebooks on this record can import it.","the statistics. Other notebooks on this record can import it, before numpy, as it fixes the processor code\n  that numpy and OpenBLAS use so that the numbers do not depend on the machine.")]:
    if s.count(a)!=1: print("MISS",a[:60]); 
    s=s.replace(a,b)
open(p,'w').write(s)
E
python3 $TMPDIR/e3.py; tail -5 entries/hjortkjr-2018/README.md; git diff --stat
```

```
- `reproduce_hjortkjr_2018.ipynb`: the analysis. Most of its run time is streaming and cleaning the EEG.
- `nback.py`: streams the zip, cleans each subject, and computes band power, TRFs, prediction accuracy, the noise floor and
  the statistics. Other notebooks on this record can import it, before numpy, as it fixes the processor code
  that numpy and OpenBLAS use so that the numbers do not depend on the machine.
 entries/hjortkjr-2018/README.md                    |  10 +-
 entries/hjortkjr-2018/nback.py                     |  26 +++-
 .../hjortkjr-2018/reproduce_hjortkjr_2018.ipynb    | 135 ++++++++++++---------
 3 files changed, 106 insertions(+), 65 deletions(-)
```

**Agent**

Now the record: corrected notes and findings, plus the round 2 verification with the verifier's own words.

**Agent calls Bash**

```bash
cat > $TMPDIR/e4.py <<'E'
import yaml,sys,os
sys.path.insert(0,os.environ['TMPDIR']); from y import dump
p='attempts/hjortkjr-2018-01.yaml'; d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}; R={r['claim']:r for r in d['verifications'][0]['results']}
def rp(o,k,*prs):
    for a,b in prs:
        assert o[k].count(a)==1,(o.get('claim'),k,a,o[k].count(a)); o[k]=o[k].replace(a,b)
def dev(c,start,*prs):
    i,=[i for i,x in enumerate(O[c]['deviations']) if x.startswith(start)]
    t={'x':O[c]['deviations'][i]}; rp(t,'x',*prs); O[c]['deviations'][i]=t['x']
d['inputs'][0]['what']=("Forms of the ridge penalty (first derivative or identity; lambda not divided by the number of samples) and per-call "
 "standardization, read from FindTRF.m of the Telluride Decoding Toolbox, which the Methods link, and the averaging of TRFs and of r, read from its demonstration. "
 "The toolbox's default penalty is the identity (K = [10, 0]); it applies the first derivative when K is one number. No data were taken from it.")
n=lambda c,*q: rp(O[c],'notes',*q)
n('alpha-oz-decreases-2back',('11.11','11.10'))
n('theta-afz-increases-2back',('10.85','10.88'),("The F is close to the paper's 10.88; since","The F equals the paper's to two decimals; since"))
n('theta-rises-at-trial-start',('(0.97 and 0.98)','(0.98 and 0.98)'))
n('theta-no-clusters',('P = 0.020 in the main reading, at Fp1, Fpz and AFz; 0.016 to 0.022','P = 0.023 in the main reading, at Fpz and AFz; 0.020 to 0.025'))
n('theta-no-noise-effect',('p = 0.97, difference 0.0006','p = 0.96, difference 0.0008'))
n('no-2back-specific-decline-in-power-or-pupil',('-0.062','-0.061'),('-0.032','-0.031'))
n('trf-peak-amplitude-noise',('19.23','19.08'))
n('trf-peak-no-nback-effect',('F(1, 18) = 1.30','F(1, 18) = 1.32'),('= 0.027 with','= 0.026 with'),
  ('The outcome rests on the main reading of O4 and O5.',"The outcome rests on the main reading of O4 and O5, which the paper does not settle. The toolbox's own default penalty and its demonstration are O4b and O5b, under which the claim would be partially reproduced."))
dev('trf-peak-no-nback-effect','Assumed.',('The derivative penalty (O4a) is adopted as the default of the toolbox the Methods link, and joined',
 "The derivative penalty (O4a) is adopted because the Methods say 'a quadratic penalty term (Lalor & Foxe, 2010)' with one number for lambda, and the toolbox they link refers its derivative penalty to Lalor et al. (2006) and applies it when given one number. It is not the toolbox's default, which is the identity. Joined"),
 ('trials (O5a) as the plain','trials (O5a) are adopted as the plain'),
 ("experimental conditions'.","experimental conditions'. The toolbox's demonstration goes against this, as it averages the TRFs of single trials."),
 ('p = 0.027.','p = 0.026, and the claim would be partially reproduced.'))
n('entrainment-topography',('0.0725','0.0727'),('0.0486','0.0487'))
n('broadband-entrainment-decreases-nback',('0.0117 (F(1, 18) = 16.10','0.0116 (F(1, 18) = 16.08'),('p = 0.017','p = 0.016'),('76%','81.8%'))
n('broadband-entrainment-decreases-noise',('12.38, p = 0.0025','12.25, p = 0.0026'),('0.0177','0.0176'))
n('broadband-entrainment-interaction',('0.24, p = 0.63','0.23, p = 0.64'),('0.0165','0.0164'),('-0.0077','-0.0078'))
n('delta-entrainment-decreases-noise',('0.0181 (F(1, 18) = 15.06, p = 0.0011','0.0180 (F(1, 18) = 14.77, p = 0.0012'))
n('delta-entrainment-decreases-nback',('0.0124 (F(1, 18) = 4.93, p = 0.040','0.0125 (F(1, 18) = 4.95, p = 0.039'),('0.052 to 0.062','0.051 to 0.061'),('it is 0.099','it is 0.091'))
dev('delta-entrainment-decreases-nback','Assumed.',('0.052 to 0.062','0.051 to 0.061'))
n('theta-entrainment-decreases-noise',('0.0171 (F(1, 18) = 4.76, p = 0.043','0.0170 (F(1, 18) = 4.65, p = 0.045'),('0.052 to 0.070','0.054 to 0.072'),('p is 0.17.','p is 0.18.'),('0.017 to 0.084','0.018 to 0.088'),
  ('The outcome rests on the main reading.',"The outcome rests on the main reading. The toolbox's demonstration supports averaging r (O6a) but goes against joining the trials (O5a); with the TRFs of single trials averaged as it does (O5b), p is 0.054."))
dev('theta-entrainment-decreases-noise','Assumed.',("as in the toolbox's demonstration.","as in the toolbox's demonstration. The same demonstration goes against the first, as it averages the TRFs of single trials (O5b), which gives p = 0.054."),('0.052 to 0.070','0.054 to 0.072'))
n('theta-entrainment-decreases-nback',('0.0130 (F(1, 18) = 6.90, p = 0.017','0.0131 (F(1, 18) = 7.02, p = 0.016'),
  ('With subject 6 put back p is 0.050, with all three who fail the 50% rule put back 0.10, and 9.5%','With only one of the three who fail the 50% rule put back it holds (p = 0.046 for subject 6, 0.022 for 10, 0.033 for 13). It is lost when subject 6 comes back with subject 10 (0.057) or 13 (0.078), or when all three do (0.094). Over all subjects, 11.0%'))
dev('theta-entrainment-decreases-nback','Assumed.',('p is 0.10','p is 0.094'))
for o in d['outcomes']:
    if o['outcome']!='blocked':
        pass
F=d['findings']
rp(F[2],'statement',('(offsets up to about 128,000 in the units of the file, no re-referencing)','(no re-referencing, and large channel offsets, up to 15,841 in the units of the file in subject 7, which the named cell shows, and about 128,000 over all subjects, in the cell tagged sanity)'))
rp(F[3],'statement',('where the EEG has a large evoked response.','where the EEG has a large evoked response (in subject 7, 20.8 peak to peak at fronto-central electrodes against 6.8 before it).'))
rp(F[4],'statement',("in 12 of 22 subjects.","in 12 of 22 subjects (counted in the cell under Cleaning, tagged sanity)."),('In subject 7, P2','In subject 7, which the named cell shows, P2'))
rp(F[5],'statement',('0.0177','0.0176'))
rp(F[7],'statement',('the first-derivative one that FindTRF.m applies by default or the identity?','the first-derivative one, which FindTRF.m applies when K is one number, or the identity, which is its default?'))
rp(F[11],'statement',('(medians, up to 6.6 times).','(medians, up to 6.6 times; counted in the first cell tagged sanity).'),('In subject 7 it','In subject 7, which the named cell shows, it'),('between trials that are not repeats)','between trials that are not repeats, also in the first sanity cell)'))
# round 1 record: attach the two loose points, correct the numbers in this attempt's own responses
R['alpha-oz-decreases-2back']['reason']+=" (Problem 1) The thresholds of the cleaning rules are the author's own, tuned to the paper's counts. This is stated, allowed by O1a and reasonable."
R['theta-rises-at-trial-start']['reason']+=" (Problem 11) Cell 3 finds a correlation of 0.821 between two trials and only notes that a duplicate would give 1. The pair is not identified or explained."
rs=lambda c,*q: rp(R[c],'response',*q)
rs('theta-rises-at-trial-start',('The conclusion and the notes say so.','The conclusion and the notes say so. The same transient explains the pair in problem 11, trials 22 and 23 of subject 22, which are different trials.'))
rs('theta-afz-increases-2back',("No change of outcome. F is 10.85 in the new run, as the ICA does not give the same digits on every machine.","No change."))
rs('theta-no-clusters',(' In the new run P is 0.016 to 0.022 over seeds.',''))
rs('broadband-entrainment-decreases-nback',('76%','81.8%'))
rs('delta-entrainment-decreases-nback',('18.6%','20.2%'))
rs('theta-entrainment-decreases-noise',('51.7%','48.8%'))
rs('theta-entrainment-decreases-nback',('it depends on leaving out subject 6 (p = 0.050 with that subject, 0.10 with all 22)','it depends on which three subjects are left out (p = 0.094 with all 22, and 11.0% of the possible choices give p < 0.05)'))

A="Agrees with every outcome. The printed outputs meet the claims-file criteria under the main reading."
num="No change of outcome. The text now gives the numbers this run prints"
V={}
for c,o in O.items():
    V[c]=dict(claim=c,agrees=True,outcome=o['outcome'],reason=A,response="No change.")
def v(c,reason=None,response=None):
    if reason: V[c]['reason']=A+" "+reason
    if response: V[c]['response']=response
yes="The assumption is reasonable. O1a is closer to the paper, and O1b gives the opposite result."
v('alpha-oz-decreases-2back',None,"No change of outcome. F is 11.10 on the fixed processor path (11.11 before).")
v('theta-afz-increases-2back','The text says "F(1, 18) = 10.85"; the output prints 10.88, equal to the paper\'s.',num+" (F = 10.88).")
v('theta-rises-at-trial-start',yes,"No change of outcome. The window ending at 10 s is now given as 0.98 at both levels, as printed.")
v('theta-no-clusters',yes+' The text says "P = 0.020 in the main reading, at Fp1, Fpz and AFz; 0.016 to 0.022 over five seeds"; the output prints P = 0.0232 at Fpz and AFz only, 0.0206 to 0.0256.',num+" (P = 0.023 at Fpz and AFz, 0.020 to 0.025 over seeds).")
v('theta-no-noise-effect',yes+' The text says "p = 0.97, difference 0.0006"; the output prints p = 0.96, 0.0009.',num+" (p = 0.96, difference 0.0008).")
v('no-2back-specific-decline-in-power-or-pupil','The assumption is reasonable. The paper names no test. The README\'s meaning of "On an assumption" does not cover this claim, where no reading changes the outcome. The text gives slopes of -0.062 and -0.032; the output prints -0.061 and -0.031.',num+". The README and the notebook's header now say that the mark is also used where the paper names no test.")
v('trf-peak-amplitude-noise','The text says "F(1, 18) = 19.23"; the output prints 19.08.',num+" (F = 19.08).")
v('trf-peak-no-nback-effect','The choice is allowed, but the reason given is wrong. The record adopts the derivative penalty "as the default of the toolbox the Methods link", but the default is K=[10,0], and order 0 is ordinary ridge. The derivative applies only when K is given as one number. It matters because the identity penalty with averaged TRFs (O4b with O5b) makes this claim partial (p = 0.026 and 0.028). The toolbox demonstration also averages TRFs.',
 "The reason is corrected in the notebook, the helper, the inputs, the deviation and the question to the authors. The derivative penalty is kept as an assumption on another basis. The Methods cite Lalor and Foxe (2010) for the penalty and give one number for lambda, and the toolbox refers its derivative penalty to Lalor et al. (2006) and applies it when given one number. The line of the toolbox that says so is now printed. The notes say that the toolbox's default and its demonstration are O4b and O5b, under which the claim would be partially reproduced, and that the demonstration goes against joining the trials. The numbers now match the output (F = 1.32, p = 0.026).")
v('entrainment-topography','The text says r = 0.0725 and 0.0486; the output prints 0.0727 and 0.0487.',num+" (0.0727 and 0.0487).")
v('broadband-entrainment-decreases-nback','The text says "0.0117 (F(1, 18) = 16.10", "p = 0.017" and "76%"; the output prints 0.0116, 16.06, 0.016 and 81.8%.',num+" (0.0116, F = 16.08, p = 0.016 with all 22 subjects, 81.8% of the choices of three).")
v('broadband-entrainment-decreases-noise','The text says "F(1, 18) = 12.38" and "0.0177"; the output prints 12.26 and 0.0176.',num+" (F = 12.25, 0.0176 with lists as the unit).")
v('broadband-entrainment-interaction','The text says "F(1, 18) = 0.24, p = 0.63", "0.0142 in 2-back" and "-0.0077"; the output prints 0.23, 0.64, 0.0141 and -0.0078.',num+" (F = 0.23, p = 0.64, 0.0142 in 2-back, interval from -0.0078).")
v('band-entrainment-above-noise-floor','The assumption is reasonable. The claim is about group means, and the alternative is stated.',"No change.")
v('delta-entrainment-decreases-noise','The text says "0.0181 (F(1, 18) = 15.06, p = 0.0011"; the output prints 0.0180, 14.81, 0.0012.',num+" (0.0180, F = 14.77, p = 0.0012).")
v('delta-entrainment-decreases-nback','The assumption is reasonable, but fragile. 4 of 16 readings pass. The text says "0.0124 (F(1, 18) = 4.93, p = 0.040", "0.052 to 0.062", "18.6%" and "p = 0.099"; the output prints 0.0125, 4.94, 0.039, 0.052 to 0.061, 20.1% and 0.092.',num+" (0.0125, F = 4.95, p = 0.039, 0.051 to 0.061 for joined r, 20.2% of the choices of three, p = 0.091 with all 22). It is still called not robust.")
v('theta-entrainment-decreases-noise','The choice is allowed, but the reason is incomplete. The record cites the demonstration in support of O6a. It does not say that the same demonstration goes against O5a. With O5b, p is 0.054. The text says "0.0171 (F(1, 18) = 4.76, p = 0.043", "0.052 to 0.070", "p = 0.17", "0.017 to 0.084", "51.7%" and "p = 0.031"; the output prints 0.0170, 4.67, 0.0445, 0.054 to 0.072, 0.18, 0.018 to 0.088, 49.0% and 0.033.',
 "The conclusion, the notes and the deviation now say that the demonstration goes against joining the trials and give p = 0.054 under O5b. Joined trials are kept as the plain reading of the Methods, as an assumption. The text now gives the numbers this run prints (0.0170, F = 4.65, p = 0.045, 0.054 to 0.072 in the six other readings, 48.8% of the choices of three). It is still called not robust.")
v('theta-entrainment-decreases-nback','Marking it as assumed is reasonable, but the subject 6 explanation needs correcting. "The theta n-back effect depends on excluding subject 6" is not supported. With subject 6 put back alone, p = 0.046 and the effect holds. It is lost when subject 6 returns with subject 10 (0.057) or 13 (0.078), or when all three return (0.094). Dependence on the choice of exclusions in general is supported, as 11.0% of choices give p < 0.05.',
 "The statement is withdrawn in the notebook, the notes and the round 1 response. The text now says that the effect depends on the choice of the three excluded subjects, that it holds with any one of the three put back alone, and in which combinations it is lost. The numbers now match the output (0.0131, F = 7.02, p = 0.016).")
d['verifications']=d['verifications'][:1]+[dict(date='2026-12-27',kind='agent',by=d['verifications'][0]['by'],
 reviewed="The full executed notebook of the round 1 revision with its conclusions and summary, the helper module, the claims file, the paper's full text and the attempt record. It did not have docs/protocol.md and did not re-run anything. It found no place where the claims file misreads the paper, and noted that no finding is rated critical and none should be. Its report is transcripts/hjortkjr-2018/verifier-2-report.md. Its main point was that much of the prose quoted a different run from the one printed. In reply, the processor code that numpy and OpenBLAS use is now fixed, so that the ICA stops at the same solution on every machine, and all text was rewritten from the new run. The numbers moved by less than 1% from those the verifier read and no outcome changed. The findings that named a cell showing only part of them now say which cell shows the rest, or the cell was extended (finding 4).",
 results=list(V.values()))]
assert all(b not in str(x) for b in ['\u2014',' rather '] for x in [d])
open(p,'w').write(dump(d,100))
E
python3 $TMPDIR/e4.py && python tools/entry.py check entries/hjortkjr-2018 2>&1 | tail; git diff attempts | grep '^+' | grep -n ": .*: " | head; grep -rn "0\.0177\|10\.85\|19\.23\|15\.06\|51\.7\|18\.6%\|0\.0725\|by default\|0\.0486" attempts/hjortkjr-2018-01.yaml entries/hjortkjr-2018/ | cut -c1-200
```

```
0 error(s)
attempts/hjortkjr-2018-01.yaml:960:          main reading. The text says "F(1, 18) = 10.85"; the output prints 10.88, equal to the paper's.
attempts/hjortkjr-2018-01.yaml:1018:          main reading. The text says "F(1, 18) = 19.23"; the output prints 19.08.
attempts/hjortkjr-2018-01.yaml:1041:          main reading. The text says r = 0.0725 and 0.0486; the output prints 0.0727 and 0.0487.
attempts/hjortkjr-2018-01.yaml:1055:          main reading. The text says "F(1, 18) = 12.38" and "0.0177"; the output prints 12.26 and 0.0176.
attempts/hjortkjr-2018-01.yaml:1077:          main reading. The text says "0.0181 (F(1, 18) = 15.06, p = 0.0011"; the output prints 0.0180,
attempts/hjortkjr-2018-01.yaml:1086:          "0.0124 (F(1, 18) = 4.93, p = 0.040", "0.052 to 0.062", "18.6%" and "p = 0.099"; the output
attempts/hjortkjr-2018-01.yaml:1098:          "0.017 to 0.084", "51.7%" and "p = 0.031"; the output prints 0.0170, 4.67, 0.0445, 0.054 to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e5.py <<'E'
import nbformat,yaml,sys,os
sys.path.insert(0,os.environ['TMPDIR']); from y import dump
def one(s,a,b): assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
p='entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb'; nb=nbformat.read(p,4)
nb.cells[97].source=one(nb.cells[97].source,'so that its numbers do not depend on the machine.','so that its numbers should not depend on the machine.')
nbformat.write(nb,p)
p='entries/hjortkjr-2018/README.md'; s=open(p).read(); s=one(s,'so that the numbers do not depend on the machine','so that the numbers should not depend on the machine'); open(p,'w').write(s)
p='entries/hjortkjr-2018/nback.py'; s=open(p).read()
s=one(s,'so that every x86-64 machine gives the same digits.','so that x86-64 machines should give the same digits.'); open(p,'w').write(s)
p='attempts/hjortkjr-2018-01.yaml'; d=yaml.safe_load(open(p)); r=d['verifications'][1]
r['reviewed']=one(r['reviewed'],'so that the ICA stops at the same solution on every machine, and all text was rewritten from the new run. The numbers moved by less than 1% from those the verifier read and no outcome changed.','so that the ICA should stop at the same solution on every machine (tested on one subject, not in the notebook, with the newer processor features turned off, which gave identical digits), and all text was rewritten from the new run. The F values of the significant effects moved by less than 1% from those the verifier read, and no outcome changed.')
open(p,'w').write(dump(d,100))
E
python3 $TMPDIR/e5.py; grep -n "—\|\brather\b" entries/hjortkjr-2018/{README.md,nback.py,reproduce_hjortkjr_2018.ipynb} attempts/hjortkjr-2018-01.yaml | cut -c1-160
rm -rf entries/hjortkjr-2018/__pycache__; date -u
python tools/entry.py all entries/hjortkjr-2018 2>&1 | tail -4; date -u
python3 $TMPDIR/dump.py executed/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb $TMPDIR/final.txt
echo "--- output differences between the two pinned runs"
python3 - <<'E'
import os,re
def outs(f): return [x.split('--- OUT\n')[1] for x in re.split(r'\n=== ',open(os.environ['TMPDIR']+'/'+f).read()) if '--- OUT\n' in x]
a,b=outs('new.txt'),outs('final.txt')
for i,(x,y) in enumerate(zip(a,b)):
    for l,m in zip(x.split('\n'),y.split('\n')):
        if l!=m: print(i,l[:110],'|',m[:110])
E
python3 -c "
import os
t=open(os.environ['TMPDIR']+'/final.txt').read().split('\n')
for l in t:
    if l.startswith('**Result') or 'put back' in l: print(l[:900])"
```

```
Sun Dec 27 10:38:23 UTC 2026
Installed kernelspec registry-hjortkjr-2018 in executed/hjortkjr-2018/.venv/share/jupyter/kernels/registry-hjortkjr-2018
0 error(s)
pass  reproduce_hjortkjr_2018.ipynb  (1105 s)
Sun Dec 27 10:57:03 UTC 2026
--- output differences between the two pinned runs
0 streamed and reduced 22 files of Zenodo record 1158410 in 798 s | streamed and reduced 22 files of Zenodo record 1158410 in 786 s
37 notebook run time: 17.4 min | notebook run time: 18.0 min
**Result: reproduced.** Alpha power at Oz is lower in 2-back, by 0.115 of the subject's mean power (F(1, 18) = 11.10, p = 0.0037, 16 of 19 subjects). All 16 readings and the three variants find it. The paper's F is larger (30.15).
**Result: reproduced.** No effect of noise on alpha power at Oz: F(1, 18) = 0.69, p = 0.42, a difference of 0.017. It is absent in all 16 readings.
**Result: reproduced.** Theta power at AFz is higher in 2-back, by 0.093 (F(1, 18) = 10.88, p = 0.0040, 12 of 19 subjects). All 16 readings and the three variants find it. The F equals the paper's 10.88 to two decimals; since the cleaning differs from the paper's, that is taken as chance.
**Result: reproduced, on an assumption.** With the automatic cleaning there is no effect of noise on theta power at AFz (F(1, 18) = 0.00, p = 0.96, difference 0.0008), in all eight readings. With no cleaning and all 22 subjects (O1b), theta is lower in high noise (difference -0.050, p = 0.0013), so the absence rests on cleaning the data, as the paper did.
**Result: reproduced.** One negative cluster of 39 electrodes covers posterior (16) and central (14) sites, P = 0.0016 (0.0004 to 0.0016 over five seeds). Every reading, both neighbourhoods and the one-sided threshold give a cluster with P of 0.0020 or less that includes both regions.
**Result: reproduced, on an assumption.** No cluster reaches P < 0.01 for n-back (P = 0.023 in the main reading, at Fpz and AFz; 0.020 to 0.025 over five seeds) or noise (no electrode passes the threshold) w
[... 19 more lines not kept]
```

**Agent**

The two pinned runs print identical results, apart from run times. Last, a tidy-up and a final check.

**Agent calls Bash**

```bash
rm -rf entries/hjortkjr-2018/__pycache__ $TMPDIR/raw*.pkl; python tools/entry.py check entries/hjortkjr-2018 | tail -3; git status --short | grep -v '^??'; git status --short entries attempts questions claims; python3 - <<'E'
import yaml,collections,subprocess
n=yaml.safe_load(open('attempts/hjortkjr-2018-01.yaml')); o=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/hjortkjr-2018-01.yaml']))
k=lambda d:[(x['claim'],x['outcome'],x.get('assumed')) for x in d['outcomes']]
print('outcomes unchanged:',k(n)==k(o),collections.Counter(x[1] for x in k(n)),'round 2 results:',len(n['verifications'][1]['results']),'findings',len(n['findings']))
E
date -u
```

```
0 error(s)
 M attempts/hjortkjr-2018-01.yaml
 M entries/hjortkjr-2018/README.md
 M entries/hjortkjr-2018/nback.py
 M entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb
 M attempts/hjortkjr-2018-01.yaml
 M entries/hjortkjr-2018/README.md
 M entries/hjortkjr-2018/nback.py
 M entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb
outcomes unchanged: True Counter({'reproduced': 19, 'blocked': 7, 'not_reproduced': 1, 'partially_reproduced': 1}) round 2 results: 28 findings 12
Sun Dec 27 10:57:18 UTC 2026
```

**Agent**

The round 2 revision of `hjortkjr-2018-01` is finished, and no outcome changed. There are still 19 reproduced, 1 partially reproduced, 1 not reproduced and 7 blocked, and nothing is under `proposed`. The final clean run passed in about 18 minutes with 0 check errors, and the conclusions match its numbers. Nothing is committed.

## Corrected
- **Text that quoted a different run:** the independent component analysis (ICA) stops at a slightly different solution depending on which processor code the maths library picks.
  - `nback.py` now fixes that code path, and all text was rewritten from the new run.
  - F values of the significant effects moved by less than 1% from those the verifier read. Two full runs printed identical results.
- **Theta n-back effect:** the statement that it depends on excluding subject 6 is withdrawn.
  - It holds with any one of the three excluded subjects put back (p = 0.046, 0.022 and 0.033).
  - It is lost when subject 6 returns with subject 10 or 13, or when all three return (p = 0.094).
- **Penalty choice:** the derivative penalty is not the toolbox's default, and every place that said so is fixed. It stays as an assumption, on two grounds:
  - The paper gives a single number for lambda and cites Lalor & Foxe (2010).
  - The toolbox applies this penalty when given one number, and refers it to Lalor et al. (2006).
- **Joining trials:** the notebook and record now say that the toolbox's demonstration goes against this choice. Averaging single-trial fits instead gives p = 0.054 for the theta noise effect.
- **Smaller points:**
  - The README's meaning of "on an assumption" now covers the claim for which the paper names no test.
  - Four findings now say which cell shows each part.
  - Two loose round 1 points are attached to claims.

## Added
- The notebook now prints the processor code in use, the ICA iterations per subject, the count of subjects with P2 marked bad, and the evoked response at time 0.
- Round 2 is recorded for all 28 claims.

## Not done
- **Machine independence is only partly tested:** one subject gave identical digits with the newer processor features turned off, but I had no second machine to try.
- **Lalor & Foxe (2010) was not read**, and the notebook says so.
- **Some points cannot be settled from the deposit:** the excluded subjects, the cleaning choices, the noise-floor level, the penalty, the joining of trials and the n-back codes. All but the n-back codes are recorded as questions for the paper's authors; the notebook says those codes are taken as given.
- **No reader question or critical-finding review was needed:** the verifier found no misreading of the paper, and no finding is rated `critical`.

## End of run

41 turns, 59 minutes, $3.20 at API prices, result: success.
