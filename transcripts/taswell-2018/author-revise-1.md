# taswell-2018 · author-revise-1 · run 51723252832

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/taswell-2018 paper questions transcripts/taswell-2018 attempts 2>/dev/null | head -80; cat transcripts/taswell-2018/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76f60aae-089d-4c3d-9b2d-bd2707ad976b/tool-results/b6dz3vg8d.txt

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
Fri Dec 25 04:39:29 UTC 2026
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
[... 220 more lines not kept]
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
ls -la entries/taswell-2018 entries/taswell-2018/* paper questions/taswell* transcripts/taswell-2018 claims/taswell* executed/*taswell* summaries/*taswell* targets/*taswell* 2>/dev/null; wc attempts/taswell-2018-01.yaml claims/taswell-2018.yaml; nproc; free -g; df -h . | tail -1
```

```
-rw-r--r-- 1 runner runner 106640 Dec 25 04:23 claims/taswell-2018.yaml
-rw-r--r-- 1 runner runner   7669 Dec 25 04:23 entries/taswell-2018/README.md
-rw-r--r-- 1 runner runner    903 Dec 25 04:23 entries/taswell-2018/entry.yaml
-rw-r--r-- 1 runner runner 131577 Dec 25 04:23 entries/taswell-2018/reproduce_taswell_2018.ipynb
-rw-r--r-- 1 runner runner     60 Dec 25 04:23 entries/taswell-2018/requirements.in
-rw-r--r-- 1 runner runner 100680 Dec 25 04:23 entries/taswell-2018/requirements.lock.txt
-rw-r--r-- 1 runner runner  34637 Dec 25 04:23 entries/taswell-2018/tokenbandit.py

entries/taswell-2018:
total 308
drwxr-xr-x   2 runner runner   4096 Dec 25 04:23 .
drwxr-xr-x 526 runner runner  20480 Dec 25 04:23 ..
-rw-r--r--   1 runner runner   7669 Dec 25 04:23 README.md
-rw-r--r--   1 runner runner    903 Dec 25 04:23 entry.yaml
-rw-r--r--   1 runner runner 131577 Dec 25 04:23 reproduce_taswell_2018.ipynb
-rw-r--r--   1 runner runner     60 Dec 25 04:23 requirements.in
-rw-r--r--   1 runner runner 100680 Dec 25 04:23 requirements.lock.txt
-rw-r--r--   1 runner runner  34637 Dec 25 04:23 tokenbandit.py

executed/taswell-2018:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,450p attempts/taswell-2018-01.yaml
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76f60aae-089d-4c3d-9b2d-bd2707ad976b/tool-results/bwl2xiqzf.txt

Preview (first 2KB):
schema_version: 3
id: taswell-2018-01
datasets:
  - archive: dandi
    id: "002098"
    version: 0.261126.1721
    doi: 10.48324/dandi.002098/0.261126.1721
    relation: primary
paper: doi:10.1073/pnas.1809833115
date: 2026-12-25
entry: taswell-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 450,889p attempts/taswell-2018-01.yaml
```

```
assumed: true
    notes: The learning rates differ across cues (F(3,15) = 28.8, p < 0.0001) but not across tasks (F(3,14)
      = 0.38, p = 0.77; p = 0.77 to 0.87 over the five seeds) in reading (a), whose denominators are those
      printed. In reading (b) the task effect has p = 0.023, and the claim would be reproduced (in four
      of the five seeds). The outcome rests on the choice of reading (a).
    deviations:
      - 'Assumed: reading (a), with Monkey by Cue and Monkey by Task as random terms, whose denominators
        (15 and 14) are the ones the paper prints.'
      - 'The paper does not give the optimizer, its bounds or its starting points. Used here: 80 random
        starts, the 10 best descended and the 3 best of those polished, learning rates from -1 to 1, inverse
        temperature 0 to 50, kappa -20 to 20 and lambda 0 to 20. Wider bounds and a single Nelder-Mead
        descent are shown as variants.'
      - Image sets shown a second time in a session (1.9% of the completed novel trials of task 1) are
        left out, since their cues are no longer new. The paper does not mention them.
  - claim: fig6c-lower-learning-rates-vs
    outcome: not_reproduced
    notebook: reproduce_taswell_2018.ipynb
    output: claim:fig6c-lower-learning-rates-vs
    notes: The mean learning rate is 0.0220 in VS and 0.0237 in controls, and Group is not significant
      (p = 0.48 in reading (a), 0.72 in (b)). Over the five seeds p is 0.48 to 0.72 in (a). The nearest
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/taswell-2018/README.md entries/taswell-2018/entry.yaml; sed -n 1,350p entries/taswell-2018/tokenbandit.py
```

```
# Taswell, Costa, Murray & Averbeck (2018) from dandiset 002098

Tests the findings of [Taswell et al. (2018)](https://doi.org/10.1073/pnas.1809833115) on
[DANDI:002098](https://dandiarchive.org/dandiset/002098/0.261126.1721), which holds the behaviour of its four control macaques and three macaques with
ventral striatum (VS) lesions on four token bandit tasks. The analysis uses 528 sessions. Of 53 claims, 31 are reproduced, 12 partially reproduced and
10 not reproduced. 13 outcomes, marked "assumption", rest on a choice of method the paper leaves open.

| Claim | Finding | Outcome |
|---|---|---|
| fig2-condition-effect | Task 1, accuracy differs by condition, and its course too | Reproduced |
| fig2-best-conditions | Task 1, best performance on 2 vs. -1 and 2 vs. -2 | Reproduced |
| fig2-no-group-difference | Task 1, no group difference | Reproduced |
| fig2-loss-loss-learning | Task 1, learning between losses, in all animals and each group | Partially reproduced |
| fig3-condition-effect | Task 2, accuracy differs by condition, and its course too | Reproduced |
| fig3-no-group-difference | Task 2, no group difference | Reproduced |
| fig3-2v1-no-group-difference | Task 2, no group difference in 2 vs. 1 | Reproduced |
| fig3-loss-loss-learning | Task 2, learning between losses over all animals, in neither group alone | Reproduced |
| fig3-null-vs-minus1-learning | Task 2, learning of 0 over -1 over all animals, in neither group alone | Partially reproduced (assumption) |
| fig3-null-vs-minus2-learning | Task 2, learning of 0 over -2 over all animals, alone only in controls | Partially reproduced |
| fig4-condition-effect | Task 3, accuracy differs by condition, and its course too | Reproduced |
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 350,900p entries/taswell-2018/tokenbandit.py; cat executed/taswell-2018/*.json executed/taswell-2018/.clean-run.json; cat questions/taswell-2018.yaml; ls papers/author-notes/taswell*
```

```
Exit code 2
    return float(x.mean()), float(r.statistic), float(r.pvalue), len(x)


def group_tests(per_animal: pd.Series, null=0.0) -> pd.DataFrame:
    """One-sample t tests over animals: all, controls, VS. `per_animal` is indexed by group, sub."""
    g = per_animal.index.get_level_values("group")
    rows = {k: t_against(per_animal[m], null)
            for k, m in {"all": g == g, "control": g == "control", "VS": g == "VS"}.items()}
    return pd.DataFrame(rows, index=["mean", "t", "p", "n"]).T


# ---------------------------------------------------------------- reinforcement learning models

# Parameters: learning rates, inverse temperature(s), kappa, lambda. Not given by the paper:
# learning rates may be negative (Fig. 6D) and are held to [-1, 1], beta to [0, 50], kappa to
# [-20, 20], lambda (a decay rate) to [0, 20]. The notebook shows wider bounds as a variant.
MODELS = {"VALENCE": dict(n_alpha=2, n_beta=1), "CUE": dict(n_alpha=4, n_beta=1),
          "LOSS_BETA": dict(n_alpha=2, n_beta=2)}
BOUNDS = dict(alpha=(-1.0, 1.0), beta=(0.0, 50.0), kappa=(-20.0, 20.0), lam=(0.0, 20.0))
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,215p attempts/taswell-2018-01.yaml
```

```
- Image sets shown a second time in a session (1.9% of the completed novel trials of task 1) are
        left out, since their cues are no longer new. The paper does not mention them.
  - claim: fig2-no-group-difference
    outcome: reproduced
    notebook: reproduce_taswell_2018.ipynb
    output: claim:fig2-no-group-difference
    notes: In reading (a), on which the criterion judges the absence, Group has F(1,5) = 0.00, p = 0.96,
      and Group by Condition F(5,25) = 0.78, p = 0.57. Mean accuracy is 0.721 in VS and 0.706 in controls.
      In reading (b), shown as a variant, Group by Condition is significant (p = 3e-14), because the differences
      between animals then count as evidence for a difference between groups.
    deviations:
      - The paper does not list the random interaction terms of its ANOVA. Both readings of the criterion
        are shown. The printed denominators fit reading (a) better than (b), but reading (a) does not
        give them exactly.
      - Image sets shown a second time in a session (1.9% of the completed novel trials of task 1) are
        left out, since their cues are no longer new. The paper does not mention them. With them kept,
        the result is shown as a variant and the outcome is the same.
  - claim: fig2-loss-loss-learning
    outcome: partially_reproduced
    notebook: reproduce_taswell_2018.ipynb
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 215,452p attempts/taswell-2018-01.yaml
```

```
are shown. The printed denominators fit reading (a) better than (b), but reading (a) does not
        give them exactly.
      - Image sets shown a second time in a session (1.9% of the completed novel trials of task 1) are
        left out, since their cues are no longer new. The paper does not mention them.
  - claim: fig5-group-effect
    outcome: not_reproduced
    notebook: reproduce_taswell_2018.ipynb
    output: claim:fig5-group-effect
    notes: Group F(1,4) = 0.55, p = 0.50, in both readings. Mean accuracy is lower in VS (0.717 against
      0.744), in the direction of the paper, but within the spread of the animals. The paper's F(1,31)
      has more denominator degrees of freedom than six animals give. Variant (c), which tests Group against
      the variance between sessions, gives F(1,97) = 12.03, p = 0.0008. Question for the paper's authors.
      How the denominators for Group in tasks 3 and 4 arise is open. With Monkey as a random factor and
      six animals, 4 are expected.
    deviations:
      - The paper does not list the random interaction terms of its ANOVA. Both readings of the criterion
        are shown. The printed denominators fit reading (a) better than (b), but reading (a) does not
        give them exactly. Neither reading gives the 31 denominator degrees of freedom printed for Group.
      - A variant not named by the criterion, (c), tests Group against the variance between sessions.
        It does not decide the outcome.
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,660p entries/taswell-2018/tokenbandit.py
```

```
_nll(bp, na, nbeta, L, R, ch, rew, new, amap, bidx, g, H, prob, False)
    return bp, f, prob


def _bounds(n_alpha, n_beta, B):
    order = ["alpha"] * n_alpha + ["beta"] * n_beta + ["kappa", "lam"]
    return np.array([B[k][0] for k in order]), np.array([B[k][1] for k in order])


def random_starts(rng, n, n_alpha, n_beta):
    """Random starts over the usual range of each parameter (a standard choice)."""
    log = lambda lo, hi, size: np.exp(rng.uniform(np.log(lo), np.log(hi), size))
    return np.column_stack([log(0.003, 0.6, (n, n_alpha)), log(0.3, 30, (n, n_beta)),
                            rng.uniform(-0.5, 1, n), log(0.01, 5, n)])


def fit_session(arr, model, rng, starts=(80, 10, 3), B=BOUNDS):
    na, nbeta = MODELS[model]["n_alpha"], MODELS[model]["n_beta"]
    lo, hi = _bounds(na, nbeta, B)
    return _fit(random_starts(rng, starts[0], na, nbeta), starts[1], starts[2], lo, hi, na, nbeta, *arr)
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} tags={c['metadata'].get('tags',[])}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out')
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback')
        print(''.join(t))
E
python3 $TMPDIR/dump.py executed/taswell-2018/reproduce_taswell_2018.ipynb > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
3998  29503 225381 /tmp/claude-1001/nb.txt

##### [0] markdown tags=[]
# Reproducing Taswell et al. (2018) from dandiset 002098

Paper: Taswell CA, Costa VD, Murray EA, Averbeck BB (2018). Ventral striatum's role in learning
from gains and losses. *PNAS* 115(52):E12398-E12406.
[doi:10.1073/pnas.1809833115](https://doi.org/10.1073/pnas.1809833115). The claims file was written
from the version of record, full text with Methods, and its supplement (SI Appendix, Figures S1 to S6).

Dataset: [DANDI:002098](https://dandiarchive.org/dandiset/002098/0.261126.1721), version
0.261126.1721. The paper cites no dataset version. This is the only published version, so it is also
the most recent. The dandiset also holds the data of Taswell et al. (2023) (animals with amygdala
lesions) and an unpublished all-loss task (TkLL). The analysis uses the 528 sessions of the controls
and the VS group on the paper's four tasks: TkD (task 1), TkN (task 2), TkS (task 3) and TkL (task 4).

No data from outside the dandiset are used. Files are streamed into memory; the helper module
`tokenbandit.py` holds the loader and the measures, with the source of each parameter.

Readings: Where the claims file names several readings, (a), (b) and so on, every one is run and
[... 477 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 57000 $TMPDIR/nb.txt | tail -c +28001
```

```
"2v-2", "2v-4", "1v0", "2v0", "0v-1", "0v-2", "-1v-2", "-1v-4"] if p in c.index.unique("pair")]
    fig, ax = plt.subplots(1, len(pairs), figsize=(1.45 * len(pairs), 1.9), sharey=True)
    for x, p in zip(ax, pairs):
        for g in ("control", "VS"):
            u = c[g].xs(p, level="pair").unstack("pos")
            x.errorbar(u.columns, u.mean(), u.sem(), color=COLOR[g], label=NAME[g], elinewidth=.7)
        x.axhline(.5, color=MUTED, lw=.6, ls=":"); x.set_title(p.replace("v", " vs "), fontsize=8); x.set_ylim(.3, 1.02); x.set_xlabel("Trial")
    ax[0].set_ylabel("Fraction correct"); ax[0].legend(fontsize=6, loc="lower right"); plt.tight_layout(); plt.show()
    m = c.groupby(["group", "pair", "pos"]).mean()
    print(f"Mean and SEM over animals. Plotted means run from {m.min():.3f} to {m.max():.3f}; outside the axes: {int(((m < .3) | (m > 1.02)).sum())}")

def both(task, familiar):
    show(task, familiar, ["pair", "pair:pos"])
    for r in "ab":
        n = sum(P(task, familiar, x, r) < .05 for x in ("pair", "pair:pos"))
        print(f"reading ({r}):", ["not reproduced", "partially reproduced", "reproduced"][n])

def absent(task, familiar):
    show(task, familiar, ["group", "group:pair"])
    n = sum(P(task, familiar, x) < .05 for x in ("group", "group:pair"))
[... 573 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 86000 $TMPDIR/nb.txt | tail -c +57001
```

```
["group", "pair"]).mean().groupby("group").mean()
for r in "abc":
    ok = P("TkS", False, "group", r) < .05 and g["VS"] < g["control"]
    print(f"reading ({r}):" if r != "c" else "variant (c), Group on sessions:", "reproduced" if ok else "not reproduced")
a = AOV["TkS", False, "a"]
print("Mean squares, reading (a): Group", round(a.MS["group"], 3), "| Monkey", round(a.MS["sub"], 3), "| Session", round(a.MS["session"], 3))
--- out
           effect         reading                  F        p
            Group               a      F(1,5) = 0.16    0.708
            Group               b      F(1,5) = 0.16    0.708
            Group     full blocks      F(1,5) = 0.19    0.679
            Group (c) on sessions    F(1,139) = 4.06   0.0459
Group x Condition               a     F(5,25) = 1.66     0.18
Group x Condition               b F(5,15408) = 20.76 9.89e-21
Group x Condition     full blocks     F(5,25) = 1.81    0.147

Fraction correct per animal:
pair              -1v-2   1v-1   1v-2   2v-1   2v-2    2v1
group   sub                                               
VS      Alfredo   0.512  0.743  0.752  0.837  0.847  0.659
[... 506 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 115000 $TMPDIR/nb.txt | tail -c +86001
```

```
-1", "-2/-4"]); ax[2].axhline(0, color=MUTED, lw=.6); ax[2].set_ylabel("Learning rate"); ax[2].set_xlabel("Cue"); ax[2].legend(fontsize=7)
plt.tight_layout(); plt.show()
print(f"As Figure 6A to C. Plotted means run from {lo:.3f} to {hi:.3f} (axes 0.4 to 1). Learning rates, mean and SEM over animals:")
print(m.groupby("group").agg(["mean", "sem"]).round(3).to_string())
--- out
<Figure size 900x260 with 3 Axes>
--- out
As Figure 6A to C. Plotted means run from 0.502 to 0.858 (axes 0.4 to 1). Learning rates, mean and SEM over animals:
           a+2           a+1           a-1           a-2       
          mean    sem   mean    sem   mean    sem   mean    sem
group                                                          
VS       0.023  0.003  0.053  0.010  0.011  0.003  0.000  0.002
control  0.034  0.005  0.046  0.007  0.013  0.009  0.003  0.002


##### [82] markdown tags=[]
### figs5-valence-overpredicts-task3

Claim: In task 3 the VALENCE model overpredicts performance in the 2 vs. 1 condition in both groups, most strongly in the VS group.

[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 144000 $TMPDIR/nb.txt | tail -c +115001
```

```
4  -0.0185 -0.0133 -0.0296 -0.0098  0.0038   -0.0195 -0.0259
(b) seed 4                  10.3997   0.0233      0.7557      0.4244       -0.0124  -0.0201  -0.0191 -0.0159 -0.0253 -0.0116  0.0075   -0.0197 -0.0258

Outcome by the criterion:
run
(a) seed 0                    not reproduced
(a) seed 0, untransformed     not reproduced
(a) seed 0, trials 1 to 12    not reproduced
(a) seed 1                    not reproduced
(a) seed 2                    not reproduced
(a) seed 3                    not reproduced
(a) seed 4                    not reproduced
(a) wide                      not reproduced
(a) simplex                   not reproduced
(b) seed 0                    not reproduced
(b) seed 0, untransformed     not reproduced
(b) seed 0, trials 1 to 12    not reproduced
(b) seed 1                    not reproduced
(b) seed 2                    not reproduced
(b) seed 3                    not reproduced
[... 532 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 173000 $TMPDIR/nb.txt | tail -c +144001
```

**Agent calls Bash**

```bash
head -c 201000 $TMPDIR/nb.txt | tail -c +173001
```

**Agent calls Bash**

```bash
tail -c +201001 $TMPDIR/nb.txt
```

```
0.4137     0.3648   3,15
(a) seed 4    0.2928     0.2340   0.5051     0.7194   0.7335     0.8187   0.6162     0.2765     0.3087   3,15
(a) simplex   0.3246     0.5837   0.1684     0.4722   0.0213     0.9265   0.5916     0.7238     0.1524   3,15
(a) wide      0.2892     0.2107   0.0382     0.6092   0.5391     0.7774   0.9293     0.8672     0.3676   3,15
(b) seed 0    0.2927     0.0390   0.4467     0.6464   0.5410     0.7467   0.6672     0.1280     0.4089  3,432
(b) seed 1    0.2794     0.0221   0.5621     0.6736   0.4021     0.4772   0.5940     0.0962     0.8312  3,432
(b) seed 2    0.2928     0.0386   0.5616     0.6775   0.5208     0.7466   0.6434     0.1538     0.4090  3,432
(b) seed 3    0.2794     0.0222   0.5027     0.7131   0.5185     0.7524   0.6451     0.1513     0.4010  3,432
(b) seed 4    0.2928     0.0384   0.5051     0.7169   0.7335     0.8401   0.6162     0.0781     0.2796  3,432
(b) simplex   0.3246     0.7036   0.1684     0.5108   0.0213     0.9567   0.5916     0.4965     0.1057  3,432
(b) wide      0.2892     0.0432   0.0382     0.6895   0.5391     0.7489   0.9293     0.8281     0.4058  3,432

Outcome by the criterion:
run
(a) seed 0     not reproduced
(a) seed 1     not reproduced
(a) seed 2     not reproduced
(a) seed 3     not reproduced
(a) seed 4     not reproduced
(a) simplex    not reproduced
[... 485 more lines not kept]
```

```
b), it is the highest in all 16 cases, but the corrected tests do not hold in tasks 2 and 4.

##### [140] markdown tags=[]
### fig7ab-aborts-no-group-effect

Claim: The rate of aborted trials does not differ between groups, and task does not interact with other variables.

> There were, however, no interactions of task with other variables, and there was no effect of group ... F(1,5) = 2.26, P = 0.189 ... F(1,5) = 0.85, P = 0.400]

(Results, Aborted Trials and Reaction Times, paragraph 1; Figure 7A and 7B)

##### [141] code tags=['claim:fig7ab-aborts-no-group-effect']
def judge(p, r="a"):
    g = [p[r, f, "group"] >= .05 for f in (False, True)]; i = all(p[r, f, "group:task"] >= .05 for f in (False, True))
    return "not reproduced" if not any(g) else "reproduced" if all(g) and i else "partially reproduced"
for y, note in (("aborted", "(main)"), ("aborted_of_started", "(variant)"), ("arcsine", "(variant)")):
    p = nested(y, ["group", "group:task", "group:cond"], note); print("judged on (a):", judge(p), "| variant (b):", judge(p, "b"), "\n")
print("Mean aborted fraction per animal:"); print(S.groupby(["familiar", "group", "sub"]).aborted.mean().unstack(0).round(3).to_string())
--- out
aborted (main)
[... 507 more lines not kept]
```

```
no group by condition effect.

> there were differences across conditions (Condition; F(9,50) = 53.9, p < 0.001). There was also an effect of group (Group; F(1,20) = 7.8, p = 0.011), but no effect of group by condition (Group x Condition; F(9,41) = 0.8, p = 0.580)

(Supplement, text under Figure S2)

##### [167] code tags=['claim:figs2-familiar-effects']
show("TkN", True, ["pair", "group", "group:pair"])
for r in "abc":
    n = int(P("TkN", True, "pair", r) < .05) + int(P("TkN", True, "group", r) < .05) + int(P("TkN", True, "group:pair", r) >= .05)
    print(f"reading ({r}):" if r != "c" else "variant (c), Group on sessions:", "reproduced" if n == 3 else "partially reproduced" if n == 2 else "not reproduced")
_ = group_means("TkN", True)
curves("TkN", True)
--- out
           effect         reading                   F        p
        Condition               a     F(9,45) = 47.84 4.23e-20
        Condition               b F(9,15351) = 550.47        0
            Group               a       F(1,5) = 1.34    0.299
            Group               b       F(1,5) = 1.34    0.299
            Group (c) on sessions     F(1,124) = 9.71  0.00228
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import yaml
c=yaml.safe_load(open('claims/taswell-2018.yaml'))
print({k:(v if k!='claims' else len(v)) for k,v in c.items() if k!='checks'})
want="fig3-null-vs-minus1-learning fig4-group-effect fig5-group-effect fig3-null-vs-minus2-learning fig4-loss-loss-learning deficit-specific-to-gain-pairs figs5-other-fits-unbiased fig6ab-cue-matches-behavior fig6c-lower-learning-rates-vs fig6c-learning-rates-by-cue-and-task bic-prefers-cue-model fig7ab-aborts-by-condition-and-task fig7-loss-loss-aborts-familiar-higher fig7cd-rt-by-condition-and-task fig7ab-loss-loss-most-aborted figs2-familiar-effects zero-token-loss-choices".split()
for x in c['claims']:
    if x['id'] in want: print('\n##',x['id'],'\nEXP',x.get('expected'),'\nCRIT',x.get('criterion'),'\nDEP',x.get('depends_on'), x.get('statistics'))
E
python3 $TMPDIR/c.py; sed -n 1,60p claims/taswell-2018.yaml
```

```
{'schema_version': 2, 'paper': 'doi:10.1073/pnas.1809833115', 'claims': 53}

## fig3-null-vs-minus1-learning 
EXP None 
CRIT Novel blocks, 0 vs. -1 condition. Learning is a positive correlation between choice accuracy and trial (Results, Deterministic RL of Stimulus-Outcome Associations, paragraph 3), taken here as one coefficient per animal over trial positions 1 to 12, tested against zero with a t test over animals, as the degrees of freedom (animals minus 1) imply. The level of the correlation is open. The readings are (a) the correlation of each animal's accuracy averaged over sessions with trial, and (b) the correlation per session, averaged within animal. The paper does not name the coefficient; Pearson is used as the standard choice. Reproduced when the mean correlation is positive with p < 0.05 for all animals and p >= 0.05 in each group; partially reproduced when it holds for all animals but a group is also significant. 
DEP None [{'about': 'all animals', 'test': 'one-sample t test across animals', 'statistic': 't(6) = 3.9', 'p': 0.007, 'n': '7 monkeys'}, {'about': 'controls', 'test': 'one-sample t test across animals', 'statistic': 't(3) = 2.9', 'p': 0.062, 'n': '4 monkeys'}, {'about': 'VS', 'test': 'one-sample t test across animals', 'statistic': 't(2) = 2.1', 'p': 0.164, 'n': '3 monkeys'}]

## fig3-null-vs-minus2-learning 
EXP None 
CRIT Novel blocks, 0 vs. -2 condition. Learning is a positive correlation between choice accuracy and trial (Results, Deterministic RL of Stimulus-Outcome Associations, paragraph 3), taken here as one coefficient per animal over trial positions 1 to 12, tested against zero with a t test over animals, as the degrees of freedom (animals minus 1) imply. The level of the correlation is open. The readings are (a) the correlation of each animal's accuracy averaged over sessions with trial, and (b) the correlation per session, averaged within animal. The paper does not name the coefficient; Pearson is used as the standard choice. A 
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "abort|ANOVA|random|multcompare|fminsearch|optimi|maximum|bayes|BIC|errors per|6C|fig\. 7|figure 7|trials were" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/*attempt* 2>/dev/null | grep -n -A90 '"verifications"' | head -180; ls schemas; head -40 questions/$(ls questions | head -3 | tail -1); grep -ln "round: 1" attempts/*.yaml | tail -2; wc -c questions/* | sort -n | tail -3; which pdftoppm; python3 -c "import fitz" 2>&1
```

```
Exit code 1
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
411-        "properties": {
412-          "date": {
413-            "type": "string",
414-            "format": "date"
415-          },
416-          "kind": {
417-            "enum": [
418-              "agent",
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 362,400p paper/*.txt; sed -n 795,815p paper/*.txt; date -u; cat tools/entry.py | sed -n 1,60p; grep -n "round-1\|round 1" -r attempts/*.yaml | grep reviewed | tail -3; awk '/^verifications/{f=1} f' $(grep -l "^verifications" attempts/*.yaml | tail -1) | head -40; ls ~/.cache/uv >/dev/null 2>&1; ls executed/taswell-2018/.venv/bin | head -30
```

Result: not kept, because it reads the paper's text.

**Agent**

Both disagreements turn on which open reading to adopt. I'll check the figures the verifier compared against.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.pdf",
 "pages": "5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,re
c={x['id']:x for x in yaml.safe_load(open('claims/taswell-2018.yaml'))['claims']}
for i in ["fig2-loss-loss-learning","fig3-loss-loss-learning","fig3-null-vs-minus1-learning","fig3-null-vs-minus2-learning","fig4-loss-loss-learning","fig5-loss-loss-learning"]:
    print(i,[(s['about'],s['statistic'],s['p']) for s in c[i]['statistics']])
a={x['claim']:x['outcome'] for x in yaml.safe_load(open('attempts/taswell-2018-01.yaml'))['outcomes']}
v={}
for l in open('transcripts/taswell-2018/verifier-1-report.md'):
    m=re.match(r'\| ([\w-]+) \| (\w+)(.*?)\| (.*) \|$',l)
    if m and m[1] in a: v[m[1]]=(m[2],m[3],m[4])
print(len(a),len(v),[(k,a[k],v[k][:2]) for k in a if a[k]!=v[k][0]])
E
ls docs/agents; cat docs/agents/author-revise* | head -60; which matlab octave R; which pdftoppm mutool gs convert
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.supp.pdf"
}
```

```
Exit code 1
fig2-loss-loss-learning [('all animals', 't(6) = 9.1', 0.001), ('controls', 't(3) = 6.9', 0.006), ('VS', 't(2) = 13.4', 0.005)]
fig3-loss-loss-learning [('all animals', 't(6) = 3.3', 0.016), ('controls', 't(3) = 2.3', 0.103), ('VS', 't(2) = 3.1', 0.092)]
fig3-null-vs-minus1-learning [('all animals', 't(6) = 3.9', 0.007), ('controls', 't(3) = 2.9', 0.062), ('VS', 't(2) = 2.1', 0.164)]
fig3-null-vs-minus2-learning [('all animals', 't(6) = 5.7', 0.001), ('controls', 't(3) = 3.5', 0.037), ('VS', 't(2) = 4.1', 0.053)]
fig4-loss-loss-learning [('all animals', 't(6) = 2.7', 0.037), ('controls', 't(3) = 3.3', 0.045), ('VS', 't(2) = 0.7', 0.523)]
fig5-loss-loss-learning [('all animals', 't(5) = 10.8', 0.001), ('controls', 't(2) = 5.2', 0.035), ('VS', 't(2) = 14.6', 0.004)]
53 53 [('fig3-null-vs-minus1-learning', 'partially_reproduced', ('reproduced', ', (b) only ')), ('figs5-other-fits-unbiased', 'not_reproduced', ('partially_reproduced', ', (b) only '))]
answer.md
author-again.md
author-answers.md
author-revise-3.md
author-revise.md
author.md
claims-check.md
claims.md
paper-match.md
reconcile.md
recorder.md
verifier-1.md
[... 20 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1809833115.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/taswell-2018 && cat > $TMPDIR/load.py <<'E'
import sys,time; sys.path.insert(0,'.')
import tokenbandit as tb, pickle, os
t=time.time(); a=tb.list_assets(); p=a[a.group.isin(["control","VS"])&a.task.isin(tb.TASKS)]
T=tb.load_trials(p); T.to_pickle(os.environ['TMPDIR']+'/T.pkl'); p.to_pickle(os.environ['TMPDIR']+'/paper.pkl')
print(len(T),T.session.nunique(),time.time()-t)
E
../../executed/taswell-2018/.venv/bin/python $TMPDIR/load.py; cd ../..; date -u
```

```
851120 528 119.17428064346313
Fri Dec 25 04:42:59 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/taswell-2018 && python3 - <<'E'
p='tokenbandit.py'; s=open(p).read()
s=s.replace('''    rows = []
    for i, term in enumerate(terms):
        target = np.array(ems[i])
''','''    rows, weights = [], {}
    for i, term in enumerate(terms):
        target = np.array(ems[i])
''')
s=s.replace('''        den = w @ rms
''','''        weights[term] = pd.Series(w, index=random + ["error"])
        den = w @ rms
''')
s=s.replace('''    return pd.DataFrame(rows).set_index("term")


NEST =''','''    out = pd.DataFrame(rows).set_index("term")
    out.attrs = {"weights": pd.DataFrame(weights).T, "ems": pd.DataFrame(ems, index=terms, columns=random + ["error"]),
                 "random_ms": pd.Series(rms, index=random + ["error"]), "random_df": pd.Series(rdf, index=random + ["error"])}
    return out


NEST =''')
s=s.replace('''def accuracy_anova(c, reading="a"):
    """Readings (a) and (b) of the criteria."""
    fixed = ["group", "pair", "pos", "group:pair", "group:pos", "pair:pos", "group:pair:pos"]
    rnd = ["sub", "session"] + (["sub:pair", "sub:pos", "sub:pair:pos"] if reading == "a" else [])
''','''# Random terms of the accuracy ANOVA: the readings (a) and (b) of the criteria, and other sets that are not
# readings, run only to see whether one of them gives the printed degrees of freedom of Group.
RANDOM = {"a": ["sub", "session", "sub:pair", "sub:pos", "sub:pair:pos"], "b": ["sub", "session"],
          "no 3-way": ["sub", "session", "sub:pair", "sub:pos"], "+ session x condition": ["sub", "session", "sub:pair", "sub:pos", "sub:pair:pos", "session:pair"],
          "no monkey": ["session", "sub:pair", "sub:pos", "sub:pair:pos"], "no monkey, no 3-way": ["session", "sub:pair", "sub:pos"],
          "session only": ["session"]}


def accuracy_anova(c, reading="a"):
    """Readings (a) and (b) of the criteria, or another set of random terms in `RANDOM`."""
    fixed = ["group", "pair", "pos", "group:pair", "group:pos", "pair:pos", "group:pair:pos"]
    rnd = RANDOM[reading]
''')
open(p,'w').write(s)
E
cat > $TMPDIR/n.py <<'E'
import os; os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
import sys,time; sys.path.insert(0,'.')
import tokenbandit as tb, pandas as pd, warnings; warnings.filterwarnings("ignore")
T=pd.read_pickle(os.environ['TMPDIR']+'/T.pkl'); T=T[T.done]
C={(k,f):tb.accuracy_cells(T,k,f) for k in tb.TASKS for f in (False,True)}
t=time.time()
jobs=[((k,r),C[k],r) for k in C for r in ("a","no 3-way","no monkey","no monkey, no 3-way","session only")]
A=tb.accuracy_anovas(jobs)
for (k,r),a in A.items():
    x=a.loc[['group','pair','group:pair','pair:pos']]
    print(k,r,' | '.join(f"{i} F({q.df:.0f},{q.ddf:.1f})={q.F:.2f} p={q.p:.3g}" for i,q in x.iterrows()),'W',a.attrs['weights'].loc['group'].round(4).to_dict())
print(time.time()-t)
t=time.time(); a=tb.accuracy_anova(C["TkL",False],"+ session x condition"); print(time.time()-t); print(a, a.attrs['weights'].loc['group'].to_dict())
E
time timeout 600 ../../executed/taswell-2018/.venv/bin/python $TMPDIR/n.py
```

```
('TkD', False) a group F(1,5.0)=0.00 p=0.959 | pair F(5,25.0)=68.77 p=8.19e-14 | group:pair F(5,25.0)=0.78 p=0.571 | pair:pos F(85,439.7)=11.82 p=2.62e-72 W {'sub': 0.9845, 'session': 0.0155, 'sub:pair': 0.0, 'sub:pos': 0.0, 'sub:pair:pos': 0.0, 'error': 0.0}
('TkD', False) no 3-way group F(1,5.0)=0.00 p=0.959 | pair F(5,25.0)=68.77 p=8.19e-14 | group:pair F(5,25.0)=0.78 p=0.571 | pair:pos F(85,15298.0)=10.82 p=1.95e-135 W {'sub': 0.9845, 'session': 0.0155, 'sub:pair': 0.0, 'sub:pos': 0.0, 'error': 0.0}
('TkD', False) no monkey group F(1,60.7)=0.07 p=0.788 | pair F(5,25.1)=68.77 p=8.17e-14 | group:pair F(5,25.1)=0.78 p=0.571 | pair:pos F(85,440.8)=11.81 p=2.54e-72 W {'session': 1.0, 'sub:pair': 0.9922, 'sub:pos': 0.9922, 'sub:pair:pos': -0.9922, 'error': -0.9922}
('TkD', False) no monkey, no 3-way group F(1,60.0)=0.07 p=0.788 | pair F(5,25.1)=68.77 p=8.17e-14 | group:pair F(5,25.1)=0.78 p=0.571 | pair:pos F(85,15303.0)=10.14 p=9.96e-125 W {'session': 1.0, 'sub:pair': 0.9922, 'sub:pos': 0.9922, 'error': -1.9844}
('TkD', False) session only group F(1,139.0)=0.19 p=0.661 | pair F(5,15413.0)=1025.17 p=0 | group:pair F(5,15413.0)=13.66 p=2.5e-13 | pair:pos F(85,15413.0)=9.85 p=3.22e-120 W {'session': 1.0, 'error': 0.0}
('TkD', True) a group F(1,5.0)=0.99 p=0.366 | pair F(5,25.0)=156.74 p=5.14e-18 | group:pair F(5,25.0)=17.24 p=2.16e-07 | pair:pos F(25,124.0)=1.36 p=0.14 W {'sub': 1.0042, 'session': -0.002, 'sub:pair': 0.0, 'sub:pos': 0.0, 'sub:pair:pos': 0.0, 'error': -0.0022}
('TkD', True) no 3-way group F(1,5.0)=0.99 p=0.365 | pair F(5,25.0)=157.25 p=4.94e-18 | group:pair F(5,25.0)=17.34 p=2.05e-07 | pair:pos F(25,4724.0)=1.03 p=0.422 W {'sub': 1.0042, 'session': -0.002, 'sub:pair': 0.0, 'sub:pos': 0.0, 'error': -0.0022}
('TkD', True) no monkey group F(1,34.9)=3.24 p=0.0804 | pair F(5,25.0)=156.86 p=5.1e-18 | group:pair F(5,25.0)=17.25 p=2.15e-07 | pair:pos F(25,123.9)=1.35 p=0.142 W {'session': 0.9984, 'sub:pair': 1.0009, 'sub:pos': 1.0013, 'sub:pair:pos': -1.0008, 'e
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/f.py <<'E'
import os; os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
import sys,time; sys.path.insert(0,'.')
import tokenbandit as tb, pandas as pd, numpy as np, warnings; warnings.filterwarnings("ignore")
T=pd.read_pickle(os.environ['TMPDIR']+'/T.pkl')
F=tb.Fits(T,workers=3); sd=tb.seed("fig6c-gain-cue-learning-rates")
t=time.time(); f,_=F.fit("CUE",sd); print('fit s',time.time()-t)
def rep(f,lab):
    m=f.groupby(["group","sub","task"])[tb.CUES].mean().groupby(["group","sub"]).mean().groupby("group").mean()
    s=f[f.task=="TkS"].groupby(["group","sub"])[tb.CUES].mean().groupby("group").mean()
    print('\n##',lab,len(f)); print(pd.concat({"6C":m,"6D":s}).round(3).to_string())
    for r in "ab":
        a=tb.rate_anova(f,reading=r); g=tb.rate_anova(f,tb.CUES[:2],r); l=tb.rate_anova(f,tb.CUES[2:],r); k=tb.rate_anova(f,reading=r,task="TkS")
        print(r,dict(G=a.p["group"],GC=a.p["group:cue"],gainG=g.p["group"],gainGC=g.p["group:cue"],lossG=l.p["group"],lossGC=l.p["group:cue"],T3GC=k.p["group:cue"],Task=a.p["task"],ddfG=a.ddf["group"]), a.attrs["weights"].loc["group"].round(2).to_dict() if lab=='main' else '')
rep(f,"main")
b=(f.beta>=50-1e-6)|(f.kappa.abs()>=20-1e-6)|(f[tb.CUES].abs().max(axis=1)>=1-1e-6)|(f.lam>=20-1e-6)
print(b.groupby([f.group,f['sub']]).agg(['sum','size']))
rep(f[~b].reset_index(drop=True),"no bound")
md=f.groupby(["group","sub","task"])[tb.CUES].median(); print(md.groupby(["group","sub"]).mean().groupby("group").mean())
g=f.copy(); g[tb.CUES]=g[tb.CUES].mul(g.beta,axis=0); rep(g,"alpha*beta")
for hi in (20.,5.,3.,2.):
    B=dict(tb.BOUNDS,beta=(0.,hi))
    # key ignores beta; bypass cache
    F.cache.clear(); h,_=F.fit("CUE",sd,B=B); v,_=F.fit("VALENCE",sd,B=B)
    rep(h,f"beta<= {hi}"); w=(h.bic<v.bic).groupby([h.group,h['sub'],h.task]).mean().groupby(["group","sub"]).mean(); print(tb.group_tests(w,.5).round(3).to_string(), w.droplevel(0).round(2).to_dict(), "nll loss",(h.nll-f.nll).median(), (h.beta>=hi-1e-6).mean())
E
cat > $TMPDIR/r.py <<'E'
import os; os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
import sys,time; sys.path.insert(0,'.')
import tokenbandit as tb, pandas as pd, numpy as np, warnings; warnings.filterwarnings("ignore")
T=pd.read_pickle(os.environ['TMPDIR']+'/T.pkl')
print(T.columns.tolist())
short=T.hold_ms!=500; early=T.done&(T.rt_acquire<80)
V={"all":T,"no short hold":T[~short],"no <80":T[~early],"neither":T[~short&~early]}
S={k:tb.session_conditions(v) for k,v in V.items()}
for y in ("rt_leave","rt_acquire","aborted"):
    for k,s in S.items():
        if y=="aborted" and k in("no <80","neither"): continue
        for r in "ab":
            o=[]
            for fam in(False,True):
                a=tb.nested_anova(s,y,fam,r); o.append({x:round(a.p[x],4) for x in("cond","task","group","group:task","group:cond")}|{"Ft":round(a.F["task"],2)})
            print(y,k,r,o)
for k in("all","no short hold"):
  for tk in tb.TASKS[:2]:
    c=tb.accuracy_cells(V[k],tk,False); a=tb.accuracy_anova(c); print(k,tk,a.loc[["group","pair","group:pair"],["F","p"]].round(4).to_dict('index'))
    for p in(["-1v-2"] if tk=="TkD" else["-1v-2","0v-1","0v-2"]):
        x,_,_=tb.learning(V[k],tk,p); print(p,{r:tb.group_tests(x[r]).p.round(4).to_dict() for r in "ab"})
E
PY=../../executed/taswell-2018/.venv/bin/python
(timeout 900 $PY $TMPDIR/f.py > $TMPDIR/f.out 2>&1) & (timeout 900 $PY $TMPDIR/r.py > $TMPDIR/r.out 2>&1) & wait; cat $TMPDIR/f.out; cat $TMPDIR/r.out; date -u
```

```
fit s 17.782083988189697

## main 528
              a+2    a+1    a-1    a-2
   group                              
6C VS       0.023  0.053  0.008  0.000
   control  0.032  0.046  0.014  0.003
6D VS       0.026  0.048 -0.013 -0.007
   control  0.032  0.048 -0.003 -0.003
a {'G': np.float64(0.7567202278535421), 'GC': np.float64(0.648060570281275), 'gainG': np.float64(0.917797188570983), 'gainGC': np.float64(0.09782999923269388), 'lossG': np.float64(0.6705826531654402), 'lossGC': np.float64(0.7999886631702388), 'T3GC': np.float64(0.42049436718234134), 'Task': np.float64(0.8825450922621568), 'ddfG': np.float64(19.758059020286957)} {'sub': 0.25, 'session': 0.04, 'sub:cue': 0.0, 'sub:task': 0.71, 'error': 0.0}
b {'G': np.float64(0.6285143868688491), 'GC': np.float64(0.2948512735457953), 'gainG': np.float64(0.802655353256956), 'gainGC': np.float64(0.025184396279642283), 'lossG': np.float64(0.6156266278539562), 'lossGC': np.float64(0.8201385806083907), 'T3GC': np.float64(0.4802802081442542), 'Task': np.float64(0.04339764006932541), 'ddfG': np.float64(5.056734816337488)} {'sub': 0.99, 'session': 0.01, 'error': 0.0}
                  sum  size
group   sub                
VS      Alfredo    15    77
        Form       11    81
        Grim       15    76
control Boom       21    81
        Prima      24    61
        Sparkles   26    77
        Uno        11    75
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='tokenbandit.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('key = (model, sd, starts, B["alpha"])','key = (model, sd, starts, tuple(sorted(B.items())))')
r('def _simulate(p, na, L, R, vals, omit, cash, start, new, amap, uni):','def _simulate(p, na, L, R, vals, omit, cash, start, new, amap, uni, ch, change):')
r('''    drawn from the model and tokens kept as in the task (never below zero). Returns 1 where the
    better cue is chosen."""''','''    drawn from the model and tokens kept as in the task (never below zero). Returns 1 where the
    better cue is chosen, and writes the side chosen and the change in tokens to `ch` and `change`."""''')
r('''        tok += rew
''','''        tok += rew
        ch[t], change[t] = c, rew
''')
r('''def simulate(fits: Fits, model: str, sd: int, n_sim=20):
    """Mean over `n_sim` simulated runs of each session, one value per novel trial."""
    f, _ = fits.fit(model, sd)
    na = MODELS[model]["n_alpha"]
    names = [c for c in f.columns if c.startswith("a") and c != "agree"] + ["beta", "kappa", "lam"]
    out = []
    for i, d in enumerate(fits.data):
        L, R, _, _, new, amap, _ = fits.arrays[model][i]
        big = -4.0 if d.task.iloc[0] == "TkL" else -2.0
        vals = np.array([2.0, 1.0, 0.0, -1.0, big])
        omit = (d.draw <= 5).values if d.task.iloc[0] == "TkS" else np.zeros(len(d), bool)
        cash = np.r_[True, (d.cashout.values[1:] != d.cashout.values[:-1])]
        rng = np.random.default_rng([sd, i, 7])
        p = f.loc[i, names].values.astype(float)
        s = np.zeros(len(d))
        for _ in range(n_sim):
            s += _simulate(p, na, L, R, vals, omit, cash, d.tokens.values.astype(float), new, amap,
                           rng.random(len(d)))
        out.append(s / n_sim)
    return np.concatenate(out)
''','''def parameter_names(f):
    return [c for c in f.columns if c.startswith("a") and c != "agree"] + ["beta", "kappa", "lam"]


def simulate_session(fits: Fits, model: str, i: int, p, rng, n_sim=1):
    """Session `i` simulated with parameters `p`: the mean over runs of better-cue choices, and the
    side chosen and change in tokens of the last run."""
    d = fits.data[i]
    L, R, _, _, new, amap, _ = fits.arrays[model][i]
    big = -4.0 if d.task.iloc[0] == "TkL" else -2.0
    vals = np.array([2.0, 1.0, 0.0, -1.0, big])
    omit = (d.draw <= 5).values if d.task.iloc[0] == "TkS" else np.zeros(len(d), bool)
    cash = np.r_[True, (d.cashout.values[1:] != d.cashout.values[:-1])]
    s, ch, change = np.zeros(len(d)), np.zeros(len(d), np.int64), np.zeros(len(d))
    for _ in range(n_sim):
        s += _simulate(np.asarray(p, float), MODELS[model]["n_alpha"], L, R, vals, omit, cash,
                       d.tokens.values.astype(float), new, amap, rng.random(len(d)), ch, change)
    return s / n_sim, ch, change


def simulate(fits: Fits, model: str, sd: int, n_sim=20):
    """Mean over `n_sim` simulated runs of each session, one value per novel trial."""
    f, _ = fits.fit(model, sd)
    P = f[parameter_names(f)].values.astype(float)
    return np.concatenate([simulate_session(fits, model, i, P[i], np.random.default_rng([sd, i, 7]), n_sim)[0]
                           for i in range(len(P))])


def recover(fits: Fits, model: str, params: np.ndarray, sd: int, sessions=None) -> pd.DataFrame:
    """Parameter recovery: simulate one run of each session with the given parameters (token floor,
    omissions and cash-outs as in the task) and fit it again. Returns the fitted parameters."""
    items = []
    for k, i in enumerate(range(len(fits.data)) if sessions is None else sessions):
        L, R, _, _, new, amap, bidx = fits.arrays[model][i]
        _, ch, change = simulate_session(fits, model, i, params[k], np.random.default_rng([sd, i, 11]))
        items.append((k, (L, R, ch, change, new, amap, bidx)))
    res = sorted((r for part in fits.pool.map(_fit_chunk, [(items[k::16], model, sd, (80, 10, 3), BOUNDS) for k in range(16)])
                  for r in part), key=lambda r: r[0])
    return pd.DataFrame([r[1] for r in res], columns=CUES + ["beta", "kappa", "lam"])
''')
# pairs with the monkey by condition error
r('''    pairs of conditions. `task` None uses the six conditions of Fig. 7 over all tasks."""''','''    pairs of conditions. `task` None uses the six conditions of Fig. 7 over all tasks. That error does
    not hold the animals' own differences between conditions, so its p values are too small for a
    statement about animals. `p_monkey` is the variant with the Monkey by Condition error of the
    animals' means, multiplied by the same number."""''')
r('''    ll = names.index("-1v-2" if task is None else LOSS_LOSS[task])
''','''    ll = names.index("-1v-2" if task is None else LOSS_LOSS[task])
    M = d.groupby(["sub", "task", lab])[y].mean().groupby(["sub", lab]).mean().unstack()[names].values
    res = M - M.mean(axis=0) - M.mean(axis=1, keepdims=True) + M.mean()
    mdf = (M.shape[0] - 1) * (M.shape[1] - 1)
    mse_m = (res ** 2).sum() / mdf
''')
r('''            out[c] = (w @ b, tt, min(1.0, m * 2 * stats.t.sf(abs(tt), dfe)))
    return pd.DataFrame(out, index=["difference", "t", "p_bonf"]).T''','''            tm = M @ w
            pm = 2 * stats.t.sf(abs(tm.mean()) / np.sqrt(2 * mse_m / len(M)), mdf)
            out[c] = (w @ b, tt, min(1.0, m * 2 * stats.t.sf(abs(tt), dfe)), min(1.0, m * pm))
    return pd.DataFrame(out, index=["difference", "t", "p_bonf", "p_monkey"]).T''')
open(p,'w').write(s)
import json
a=json.load(open('reproduce_taswell_2018.ipynb')); b=json.load(open('../../executed/taswell-2018/reproduce_taswell_2018.ipynb'))
print(len(a['cells']),len(b['cells']),all(x['source']==y['source'] for x,y in zip(a['cells'],b['cells'])), a['cells'][1].keys(), type(a['cells'][1]['source']))
E
grep -n "CUES =" tokenbandit.py; grep -n '"FIT\|FIT.arrays\|_simulate(' tokenbandit.py
```

```
189 189 False dict_keys(['cell_type', 'id', 'metadata', 'execution_count', 'outputs', 'source']) <class 'str'>
651:CUES = ["a+2", "a+1", "a-1", "a-2"]
583:def _simulate(p, na, L, R, vals, omit, cash, start, new, amap, uni, ch, change):
625:        s += _simulate(np.asarray(p, float), MODELS[model]["n_alpha"], L, R, vals, omit, cash,
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
import json,os
src=os.environ['TMPDIR']+'/orig.ipynb'
if not os.path.exists(src): open(src,'w').write(open('reproduce_taswell_2018.ipynb').read())
nb=json.load(open(src)); C=nb['cells']; new={}
def add(after,kind,text,tags=(),id=None):
    c={"cell_type":kind,"id":id,"metadata":{"tags":list(tags)} if tags else {},"source":text.strip("\n")}
    if kind=="code": c.update(execution_count=None,outputs=[])
    new.setdefault(after,[]).append(c)
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a); C[i]['source']=s.replace(a,b)

add(4,"code",'''
# Raw fields of the first trials of one session beside the columns derived from them, and the gaze trace around the reaction time found.
row = paper[(paper["sub"] == "Uno") & (paper.task == "TkS")].iloc[0]
f = tb.open_nwb(row.url); g = f["intervals/trials"]
mine = T[T.session == f"Uno_TkS_{row.date}"].reset_index(drop=True)
raw = pd.DataFrame({k: g[k][()] for k in ("ConditionNumber", "left_nominal_tokens", "right_nominal_tokens", "chosen_cue_nominal_tokens", "random_draw", "tokens_before", "token_change_actual",
                                          "choice_presentation_time_ms", "choice_acquired_time_ms")})
raw.insert(0, "trial_status", [x.decode() for x in g["trial_status"][()]])
raw.columns = ["status", "set", "left", "right", "chosen", "draw", "before", "change", "images ms", "acquired ms"]
print(row.path, ": raw fields, first 14 trials"); print(raw.head(14).to_string())
print("\\nDerived:"); print(mine.head(14)[["pair", "pos", "familiar", "held", "done", "abort", "optimal", "rt_leave", "rt_acquire"]].to_string())
seen, pos = {}, []                        # trial position counted again with a plain loop
for s_, l, r, st, prev in zip(raw["set"], raw.left, raw.right, raw.status, raw["set"].shift()):
    if s_ != prev: seen = {}
    k = (max(l, r), min(l, r)); seen[k] = seen.get(k, 0) + (st == "completed")
    pos.append(seen[k] if st == "completed" else np.nan)
print("\\nTrial position equals a plain recount on all", len(raw), "trials:", bool(np.allclose(pos, mine.pos, equal_nan=True)))
seg = f["processing/behavior/SignalSegments"]
print("Gaze distance (degrees) from its median before the images, in the 1 ms samples around the reaction time found; the threshold is", tb.LEAVE_DEG)
for i in mine.index[mine.done & mine.rt_leave.notna()][:4]:
    first, n = int(seg["first_sample_index_zero_based"][i]), int(seg["sample_count"][i])
    eye = f[seg["nwb_series_path"][i].decode() + "/data"][first:first + n]
    on = int(raw["images ms"][i]); away = np.linalg.norm(eye[on:] - np.median(eye[on - tb.BASE_MS:on], axis=0), axis=1)
    k = int(mine.rt_leave[i])
    print(f"  trial {i}: samples {k - 3} to {k + 2} after the images:", away[k - 3:k + 3].round(2).tolist(), "; found", k, "; marker", int(mine.rt_acquire[i]))
''',("sanity",),"raw-beside-derived")

s=''.join(C[14]['source']); i0=s.index("FIT = tb.Fits(T)"); i1=s.index('sd = tb.seed("fit-check")')
C[14]['source']=s[:i0]+'''# The real, unbalanced design of task 4: sessions by condition, unequal sessions per animal.
u = tb.animal_means                                       # (session values, not animal means, are used here)
c = tb.accuracy_cells(T, "TkL", True).groupby(["group", "sub", "session", "pair"], as_index=False).y.mean()
c = c.drop(c.index[::17]).reset_index(drop=True)          # and some cells taken out
fx, rd = ["group", "pair", "group:pair"], ["sub", "session", "sub:pair"]
a = tb.anova(c, "y", fx, rd, tb.NEST)
def columns(term):
    x = np.ones((len(c), 1))
    for k in term.split(":"): x = (x[:, :, None] * tb._factor_code(c, k, tb.NEST)[:, None, :]).reshape(len(c), -1)
    return x
rss = lambda ts: (lambda X: ((c.y - X @ np.linalg.lstsq(X, c.y, rcond=None)[0]) ** 2).sum())(np.hstack([np.ones((len(c), 1))] + [columns(t) for t in ts]))
full = rss(fx + rd)
print(f"\\nUnbalanced design ({len(c)} values, {c.session.nunique()} sessions). Sum of squares against the difference in residuals between two least-squares fits:")
print(pd.DataFrame({t: {"anova": a.MS[t] * a.df[t], "two fits": rss([v for v in fx + rd if v != t]) - full} for t in fx + rd}).T.round(8).to_string())
sdv = dict(sub=.15, session=.1, error=.12); sdv["sub:pair"] = .1
ix = {t: c.groupby(t.split(":") if t != "session" else ["session"]).ngroup().values for t in rd}
sim, hit = [], []
for _ in range(600):                      # no true Group effect
    y = rng.normal(0, sdv["error"], len(c)) + sum(rng.normal(0, sdv[t], ix[t].max() + 1)[ix[t]] for t in rd)
    b = tb.anova(c.assign(y=y), "y", fx, rd, tb.NEST); sim.append(b.MS); hit.append(b.p < .05)
want = (a.attrs["ems"] * pd.Series({k: v ** 2 for k, v in sdv.items()})[a.attrs["ems"].columns]).sum(axis=1)
print("Expected mean squares by the formula and the mean over 600 simulated data sets without fixed effects, with the share of p < 0.05:")
print(pd.DataFrame({"formula": want, "simulated": pd.concat(sim, axis=1).mean(axis=1), "p < 0.05": pd.concat(hit, axis=1).mean(axis=1)}).loc[fx + rd].round(4).to_string())

FIT = tb.Fits(T)
names = tb.CUES + ["beta", "kappa", "lam"]
true = np.array([.10, .15, .05, .03, 2.0, .2, .3])
first40 = list(range(40))                 # task 1 to 4 sessions of the first animal, tokens never below zero
r = tb.recover(FIT, "CUE", np.tile(true, (40, 1)), tb.seed("fit-check"), first40)
print("\\nRecovery of one set of parameters, 40 sessions simulated with the task's token floor:")
print(pd.DataFrame({"true": true, "median": r.median().values, "25%": r.quantile(.25).values, "75%": r.quantile(.75).values}, index=names).T.round(3).to_string())
own = FIT.fit("CUE", tb.seed("fit-check"))[0]
r = tb.recover(FIT, "CUE", own[names].values, tb.seed("fit-check", 1))
print("Every session simulated once with its own fitted parameters and fitted again:")
print(pd.DataFrame({"rank correlation": {n: stats.spearmanr(own[n], r[n]).statistic for n in names}, "median true": own[names].median(), "median recovered": r.median(),
                    "mean true": own[names].mean(), "mean recovered": r.mean()}).T.round(3).to_string())

'''.replace("u = tb.animal_means                                       # (session values, not animal means, are used here)\n","")+s[i1:]

add(14,"markdown",'''
On the unbalanced design the sums of squares equal those of explicit model comparisons, the mean squares follow their formula,
and a Group effect that is not there is found at close to the nominal rate. MATLAB is not available here, so output of
`anovan` itself on one of these tasks has not been compared.

Recovery is only fair. PLACEHOLDER_RECOVERY
''',(),"recovery-discussion")

add(16,"markdown",'''
### The error term of Group

The paper prints Group with 9, 9, 70 and 31 denominator degrees of freedom in the novel blocks of tasks 1 to 4, and with 20, 32 and 40 in the
familiar blocks of tasks 2 to 4. A random Monkey factor in a group of seven or six animals gives 5 or 4. The table
shows the denominator that readings (a) and (b) use, and the result with other sets of random terms. These sets are not readings of
the criteria and decide no outcome. They ask what the paper may have run.
''',(),"group-error-term-text")
add(16,"code",'''
printed = {("TkD", False): "F(1,9) = 0.1", ("TkN", False): "F(1,9) = 0.1", ("TkS", False): "F(1,70) = 15.2", ("TkL", False): "F(1,31) = 30.7",
           ("TkD", True): "not printed", ("TkN", True): "F(1,20) = 7.8", ("TkS", True): "F(1,32) = 8.2", ("TkL", True): "F(1,40) = 6.1"}
sets = ["no 3-way", "no monkey", "no monkey, no 3-way", "session only"]
ALT = tb.accuracy_anovas([((*k, r), c, r) for k, c in CELLS.items() for r in sets])
print("Random terms: (a)", tb.RANDOM["a"], "| (b)", tb.RANDOM["b"]); print("\\n".join(f"  {r}: {tb.RANDOM[r]}" for r in sets))
fmt = lambda x: f"F(1,{x.ddf:.0f}) = {x.F:.2f}, p = {x.p:.2g}"
print("\\nGroup with each set of random terms; (c) divides by the Session mean square of reading (a):")
for k in CELLS:
    print(f"{k[0]} {'familiar' if k[1] else 'novel'}: paper {printed[k]}")
    print("    (a)", fmt(AOV[(*k, 'a')].loc["group"]), "| (b)", fmt(AOV[(*k, 'b')].loc["group"]), "| (c)", fmt(tb.group_on_sessions(AOV[(*k, 'a')])))
    print("    " + " | ".join(f"{r}: {fmt(ALT[(*k, r)].loc['group'])}" for r in sets))
print("\\nReading (a), Group: weight of each random mean square in the denominator:")
print(pd.DataFrame({f"{k[0]} {'familiar' if k[1] else 'novel'}": AOV[(*k, "a")].attrs["weights"].loc["group"] for k in CELLS}).T.round(3).to_string())
a = AOV["TkS", False, "a"]
print("\\nTask 3, novel, reading (a): expected mean squares (coefficients of the variance components)"); print(a.attrs["ems"].round(2).to_string())
print("Mean squares and degrees of freedom of the random terms:"); print(pd.DataFrame({"MS": a.attrs["random_ms"], "df": a.attrs["random_df"]}).T.round(3).to_string())
''',(),"group-error-term")
add(16,"markdown","PLACEHOLDER_GROUP",(),"group-error-term-result")

add(72,"markdown",'''
### The six learning claims under one reading

The criteria leave the level of the correlation open, and no single level gives the paper's pattern for all claims. The printed t values
stand beside those of both readings.
''',(),"learning-readings-text")
add(72,"code",'''
paper_t = {("TkD", "-1v-2"): (9.1, 6.9, 13.4), ("TkN", "-1v-2"): (3.3, 2.3, 3.1), ("TkN", "0v-1"): (3.9, 2.9, 2.1), ("TkN", "0v-2"): (5.7, 3.5, 4.1),
           ("TkS", "-1v-2"): (2.7, 3.3, 0.7), ("TkL", "-1v-4"): (10.8, 5.2, 14.6)}          # all, controls, VS, as printed in the Results
expect = {("TkD", "-1v-2"): (True, True), ("TkN", "-1v-2"): (False, False), ("TkN", "0v-1"): (False, False), ("TkN", "0v-2"): (True, False),
          ("TkS", "-1v-2"): (True, False), ("TkL", "-1v-4"): (True, True)}
out, off = [], {r: [] for r in "ab"}
for (k, p), t in paper_t.items():
    x = tb.learning(T, k, p)[0]; line = {"task": k, "pair": p, "paper t (all, controls, VS)": t}
    for r in "ab":
        g = tb.group_tests(x[r]); line[f"({r}) t"] = tuple(float(v) for v in g.t.round(1)); line[f"({r}) p"] = tuple(float(v) for v in g.p.round(4))
        line[f"({r}) outcome"] = rule(*expect[k, p])({q: (g["mean"][q] > 0, g.p[q]) for q in g.index})
        off[r] += list(np.abs(np.log(g.t.values / np.array(t))))
    out.append(line)
print(pd.DataFrame(out).set_index(["task", "pair"]).T.to_string())
print("\\nMedian ratio between the t values and the printed ones (1 is equal):", {r: round(float(np.exp(np.median(v))), 2) for r, v in off.items()})
''',(),"learning-readings")
add(72,"markdown","PLACEHOLDER_LEARN",(),"learning-readings-result")

s=''.join(C[74]['source'])
C[74]['source']=s+'''
print("\\nThe two claims it builds on, Group overall, reading (a): task 3 p =", round(P("TkS", False, "group"), 2), ", task 4 p =", round(P("TkL", False, "group"), 2))
print("For comparison, the task without a reported group effect:")
_ = by_condition("TkN")'''

s=''.join(C[95]['source'])
C[95]['source']=s+'''
print("\\nBy task, 2 vs. 1: CUE model minus behaviour (fraction correct) and p of Model vs. Behavior, reading (a) and (b), seed 0:")
k0, out = tb.seed("fig6ab-cue-matches-behavior"), []
for r, better in (("a", FIT.fit("CUE", k0)[1]), ("b", tb.simulate(FIT, "CUE", k0))):
    q = tb.performance(FIT, better, "2v1").reset_index()
    for k in tb.TASKS:
        a, diff = tb.model_vs_behavior(q[q.task == k].reset_index(drop=True)); g = diff.groupby("group").mean()
        out.append(dict(reading=r, task=k, control=g["control"], VS=g["VS"], F=a.F["mvb"], p=a.p["mvb"]))
print(pd.DataFrame(out).round(4).to_string(index=False))'''

add(124,"markdown",'''
### How far the learning-rate results rest on the fit

The learning rates here are several times smaller than those of Figure 6C and 6D. Learning rate and inverse temperature trade off, and
some fits end at a bound. The table compares the scales, and the group tests are repeated without sessions at a bound, on the animals'
medians, with a lower upper bound on the inverse temperature (5 and 2, the second chosen because it brings the rates near the figure's), and on
the product of learning rate and inverse temperature. None of these is a reading of the criteria.
''',(),"rate-robustness-text")
add(124,"code",'''
sd = tb.seed("fig6c-gain-cue-learning-rates")
f = FIT.fit("CUE", sd)[0]
edge = (f.beta >= 50 - 1e-6) | (f.kappa.abs() >= 20 - 1e-6) | (f.lam >= 20 - 1e-6) | (f[tb.CUES].abs().max(axis=1) >= 1 - 1e-6)
print("Sessions with a parameter at a bound, by animal:", edge.groupby(f["sub"]).sum().to_dict(), "in all", int(edge.sum()), "of", len(f))
low5, low2 = (FIT.fit("CUE", sd, B=dict(tb.BOUNDS, beta=(0.0, b)))[0] for b in (5.0, 2.0))
product = f.assign(**{c: f[c] * f.beta for c in tb.CUES})
sets = {"main": f, "no session at a bound": f[~edge].reset_index(drop=True), "beta at most 5": low5, "beta at most 2": low2, "simplex": FIT.fit("CUE", sd, "simplex")[0], "rate x beta": product}
by_animal = lambda d, how="mean": d.groupby(["group", "sub", "task"])[tb.CUES].agg(how).groupby(["group", "sub"]).mean().groupby("group").mean()
print("\\nLearning rates, mean over animals. Figure 6C and 6D values are read by eye from the paper's bars.")
rows = {("6C, all tasks", "paper", "control"): (.122, .146, .052, .026), ("6C, all tasks", "paper", "VS"): (.052, .107, .015, .016),
        ("6D, task 3", "paper", "control"): (.14, .17, -.015, .005), ("6D, task 3", "paper", "VS"): (.077, .15, .012, -.002)}
for fig, pick in (("6C, all tasks", lambda d: d), ("6D, task 3", lambda d: d[d.task == "TkS"])):
    for n, d in {**sets, "medians of sessions": f}.items():
        for g, v in by_animal(pick(d), "median" if n.startswith("med") else "mean").iterrows(): rows[fig, n, g] = tuple(v)
print(pd.DataFrame(rows, index=tb.CUES).T.sort_index(level=0, sort_remaining=False).round(3).to_string())
print("Median log likelihood lost per session by the lower bound on beta: at most 5,", round((low5.nll - f.nll).median(), 2), "; at most 2,", round((low2.nll - f.nll).median(), 2))
out = []
for n, d in sets.items():
    for r in "ab":
        al, ga, lo, t3 = tb.rate_anova(d, reading=r), tb.rate_anova(d, tb.CUES[:2], r), tb.rate_anova(d, tb.CUES[2:], r), tb.rate_anova(d, reading=r, task="TkS")
        out.append({"run": f"({r}) {n}", "Group": al.p["group"], "Cue": al.p["cue"], "Task": al.p["task"], "gain: Group": ga.p["group"], "gain: G x Cue": ga.p["group:cue"],
                    "loss: Group": lo.p["group"], "loss: G x Cue": lo.p["group:cue"], "task 3: G x Cue": t3.p["group:cue"]})
print("\\np values of the group tests:"); print(pd.DataFrame(out).set_index("run").round(4).to_string())
m = f.groupby(["group", "sub", "task"])[tb.CUES].median().groupby(["group", "sub"]).mean()
w = lambda x: stats.ttest_ind(x["VS"], x["control"]).pvalue
print("\\nOn the animals' medians (over sessions, then averaged over tasks), two-sample t tests between the groups: all cues p =", round(w(m.mean(axis=1)), 3), "; gain cues p =", round(w(m[tb.CUES[:2]].mean(axis=1)), 3),
      "; +2 minus +1 p =", round(w(m["a+2"] - m["a+1"]), 3), "; loss cues p =", round(w(m[tb.CUES[2:]].mean(axis=1)), 3), "; -1 minus -2 p =", round(w(m["a-1"] - m["a-2"]), 3))
a = tb.rate_anova(f)
print("\\nDenominator of Group in reading (a), weights:", a.attrs["weights"].loc["group"].round(2).to_dict(), "; degrees of freedom", round(a.ddf["group"], 1), "(the paper prints 5)")
''',(),"rate-robustness")
add(124,"markdown","PLACEHOLDER_RATES",(),"rate-robustness-result")

s=''.join(C[133]['source'])
C[133]['source']=s+'''
eye = pd.DataFrame({("novel", "control"): (.105, .15, .13, .155, .135, .215), ("novel", "VS"): (.112, .145, .135, .15, .14, .208),
                    ("familiar", "control"): (.102, .14, .125, .137, .113, .275), ("familiar", "VS"): (.11, .13, .12, .145, .13, .265)}, index=tb.MAIN_PAIRS).T
print("\\nAll bars of Figure 7A and 7B, read by eye from the paper (to about 0.005), beside both measures:")
means = {y: fig7(y).groupby(["familiar", "group"]).mean().rename(index={False: "novel", True: "familiar"}) for y in ("aborted", "share")}
print(pd.concat({"figure": eye, **{y: means[y].loc[eye.index] for y in means}}).round(3).to_string())
print("Mean absolute distance from the figure:", {y: round(float((means[y].loc[eye.index] - eye).abs().values.mean()), 4) for y in means})
rt = pd.DataFrame({("novel", "control"): (192, 195, 190, 193, 188, 199), ("novel", "VS"): (205, 206, 202, 205, 201, 210),
                   ("familiar", "control"): (193, 194, 183, 193, 182, 231), ("familiar", "VS"): (207, 200, 195, 198, 192, 228)}, index=tb.MAIN_PAIRS).T
print("\\nReaction times, Figure 7C and 7D read by eye (to about 2 ms), mean absolute distance in ms:",
      {y: round(float((fig7(y).groupby(["familiar", "group"]).mean().rename(index={False: "novel", True: "familiar"}).loc[rt.index] - rt).abs().values.mean()), 1) for y in ("rt_leave", "rt_acquire")})'''

rep(135,'''    n = sum(p[r, f, x] < .05 for f in (False, True) for x in ("cond", "task"))
''','''    if any(np.isnan(p[r, f, x]) for f in (False, True) for x in ("cond", "task")): return "undefined (an F has no positive error term)"
    n = sum(p[r, f, x] < .05 for f in (False, True) for x in ("cond", "task"))
''')
rep(138,'''largest_p=x.p_bonf.max(), holds=bool((x.difference > 0).all() and (x.p_bonf < .05).all())))''','''largest_p=x.p_bonf.max(), holds=bool((x.difference > 0).all() and (x.p_bonf < .05).all()),
                            largest_p_monkey=x.p_monkey.max(), significant_monkey=f"{int(((x.difference > 0) & (x.p_monkey < .05)).sum())} of {len(x)}"))''')
rep(138,'''def most(y, note=""):
''','''def most(y, note=""):
    # the last two columns are a variant: the Monkey by Condition error of the animals' means, which multcompare does not use
''')

add(154,"markdown",'''
### Do the departures of the data change the results?

The hold time was 315 to 420 ms in 40 sessions, which are all the sessions of the control Sparkles in tasks 1 and 2, and 21.5% of this
animal's choices reached the image within 80 ms. The tests that could depend on this are repeated without those sessions, which takes the
animal out of tasks 1 and 2, without the fast choices (reaction times only), and without both.
''',(),"departures-text")
add(154,"code",'''
short, fast = T.hold_ms != 500, T.done & (T.rt_acquire < 80)
print("Sessions of Sparkles per task with a short hold time:", T[short].groupby("task").session.nunique().to_dict(), "of", T[T["sub"] == "Sparkles"].groupby("task").session.nunique().to_dict())
cuts = {"all": S, "without short hold times": tb.session_conditions(T[~short]), "without choices under 80 ms": tb.session_conditions(T[~fast]), "without both": tb.session_conditions(T[~short & ~fast])}
out = []
for y, use in (("rt_leave", list(cuts)), ("rt_acquire", list(cuts)), ("aborted", list(cuts)[:2])):
    for n in use:
        for r in "ab":
            line = {"measure": y, "data": n, "reading": r}
            for fam, b in ((False, "nov"), (True, "fam")):
                a = tb.nested_anova(cuts[n], y, fam, r)
                line.update({f"{b} F Task": round(a.F["task"], 2), **{f"{b} p {v}": round(a.p[t], 4) for t, v in (("cond", "Cond"), ("task", "Task"), ("group", "Group"), ("group:task", "GxT"), ("group:cond", "GxC"))}})
            out.append(line)
print(pd.DataFrame(out).to_string(index=False))
print("\\nLoss-loss aborts, familiar against novel, without short hold times:")
for r, tasks in (("a", tb.TASKS), ("b", tb.TASKS[:3])):
    a, m = tb.block_type_anova(cuts["without short hold times"], tasks); print(f"  reading ({r}): p = {a.p['kind']:.3f}, familiar minus novel {(m.familiar - m.novel).mean():+.4f}")
print("\\nChoice accuracy, novel blocks, reading (a), and learning, without short hold times (three controls):")
for k in ("TkD", "TkN"):
    a = tb.accuracy_anova(tb.accuracy_cells(T[~short], k, False)); print(f"  {k}: p Condition {a.p['pair']:.2g}, Condition x Trial {a.p['pair:pos']:.2g}, Group {a.p['group']:.2f}, Group x Condition {a.p['group:pair']:.2f}")
    for p in ["-1v-2"] + ["0v-1", "0v-2"] * (k == "TkN"):
        x = tb.learning(T[~short], k, p)[0]
        for r in "ab":
            g = tb.group_tests(x[r]); print(f"    {p} ({r}): p all {g.p['all']:.4f}, controls {g.p['control']:.4f}, VS {g.p['VS']:.4f} ->", rule(*expect[k, p])({q: (g["mean"][q] > 0, g.p[q]) for q in g.index}))
''',("sanity",),"departures")
add(154,"markdown","PLACEHOLDER_DEPART",(),"departures-result")

out=[]
for i,c in enumerate(C):
    out.append(c); out+=new.get(i,[])
nb['cells']=out
json.dump(nb,open('reproduce_taswell_2018.ipynb','w'),indent=1,ensure_ascii=False); open('reproduce_taswell_2018.ipynb','a').write("\n")
print(len(out))
E
git diff --quiet HEAD -- reproduce_taswell_2018.ipynb && echo clean; python3 $TMPDIR/patch.py; tail -c 200 reproduce_taswell_2018.ipynb; git diff --stat
```

```
clean
203
aborted trials\n  depend on this."
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
 entries/taswell-2018/reproduce_taswell_2018.ipynb | 116 ++++++++++++++++++++--
 entries/taswell-2018/tokenbandit.py               |  95 +++++++++++++-----
 2 files changed, 177 insertions(+), 34 deletions(-)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/h.py <<'E'
import os,sys,json,time,re; sys.path.insert(0,'.')
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MPLBACKEND="agg")
want=set(sys.argv[1].split(','))
nb=json.load(open('reproduce_taswell_2018.ipynb')); o=json.load(open(os.environ['TMPDIR']+'/orig.ipynb'))
idx={c['id']:i for i,c in enumerate(o['cells'])}
G={}
import pandas as pd
for c in nb['cells']:
    if c['cell_type']!='code': continue
    k=str(idx.get(c['id'],c['id']))
    s=''.join(c['source'])
    if k=='1':
        s=s.split('t0 = time.time()')[0]+"\nt0=time.time(); paper=pd.read_pickle(os.environ['TMPDIR']+'/paper.pkl'); T=pd.read_pickle(os.environ['TMPDIR']+'/T.pkl')\n"
    elif k not in want: continue
    t=time.time(); print(f'\n######## {k}',flush=True); exec(compile(s,k,'exec'),G); print(f'[{time.time()-t:.1f}s]',flush=True)
if 'FIT' in G: G['FIT'].pool.shutdown()
E
PY=../../executed/taswell-2018/.venv/bin/python
# FIT made in cell 14; for B define quickly
(timeout 600 $PY $TMPDIR/h.py 4,raw-beside-derived,14 > $TMPDIR/A.out 2>&1)&
(timeout 600 $PY $TMPDIR/h.py 4,16,26,36,group-error-term,learning-readings,74,132,133,135,138,144,150,departures > $TMPDIR/B.out 2>&1)&
wait; cat $TMPDIR/A.out; grep -c . $TMPDIR/B.out; tail -5 $TMPDIR/B.out
```

```
######## 1
[1.9s]

######## 4
Token bookkeeping: change = max(tokens + emitted, 0) - tokens on 1.0000 of completed trials
Emitted outcome equals the chosen cue's value, by task: {'TkD': 1.0, 'TkL': 1.0, 'TkN': 1.0, 'TkS': 0.753}
Task 3: outcome omitted on 24.70% of trials (paper 25%), always when the recorded draw is 5 or less: True
Task 4: tokens held on the first trial after a cash-out: {4.0: 13806} (paper: four)
`optimal` is 1 exactly when the larger value was chosen: True
Task 1: most common block length, image sets 1 to 9: 108 ; sets 10 to 12: 36 (paper: novel 108, familiar 36)

Clock check with the eye traces: gaze leaves fixation after the images and before the choice marker.
  leaving found on 99.59% of completed trials; before the marker on 98.51%; median lead 21 ms; lowest session share before the marker 0.566
[0.3s]

######## raw-beside-derived
sub-Uno/sub-Uno_ses-TkS-control-20161206.nwb : raw fields, first 14 trials
                          status  set  left  right  chosen  draw  before  change  images ms  acquired ms
0             choice_hold_failed  8.0   1.0    2.0     1.0  11.0     NaN     NaN      683.0        925.0
1                      completed  8.0   1.0    2.0     2.0   3.0     0.0     0.0      778.0        991.0
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
p='tokenbandit.py'; s=open(p).read()
i=s.index('    out.attrs = {"weights"'); j=s.index('    return out\n',i)
s=s[:i]+'''    out.attrs = {"weights": pd.DataFrame(weights).to_dict(), "ems": pd.DataFrame(ems, index=terms, columns=random + ["error"]).T.to_dict(),
                 "random": {k: {"MS": m, "df": f} for k, m, f in zip(random + ["error"], rms, rdf)}}      # plain dictionaries: see `parts`
'''+s[j:]
s=s.replace('''    return out


NEST =''','''    return out


def parts(a, name):
    """What `anova` kept of an analysis: "weights" of the random mean squares in each denominator, "ems"
    (coefficients of the variance components, one row per term), or "random" (their MS and df)."""
    return pd.DataFrame(a.attrs[name]).T


NEST =''',1)
open(p,'w').write(s)
q=os.environ['TMPDIR']+'/patch.py'; t=open(q).read()
t=re.sub(r'(AOV\[\(\*k, "a"\)\]|\ba)\.attrs\["(\w+)"\]',lambda m:f'tb.parts({m[1]}, "{m[2]}")',t)
t=t.replace('pd.DataFrame({"MS": tb.parts(a, "random_ms"), "df": tb.parts(a, "random_df")}).T','tb.parts(a, "random").T')
t=t.replace('task 1 to 4 sessions of the first animal','the first animal, sessions')
open(q,'w').write(t)
E
grep -n "tb.parts" $TMPDIR/patch.py | cut -c1-170; python3 $TMPDIR/patch.py
PY=../../executed/taswell-2018/.venv/bin/python
(timeout 600 $PY $TMPDIR/h.py 14 > $TMPDIR/A.out 2>&1)&
(timeout 600 $PY $TMPDIR/h.py 16,group-error-term > $TMPDIR/B2.out 2>&1)& wait; sed -n '/######## 14/,$p' $TMPDIR/A.out; sed -n '/group-error-term/,$p' $TMPDIR/B2.out; sed -n '/######## learning-readings/,$p' $TMPDIR/B.out
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/76f60aae-089d-4c3d-9b2d-bd2707ad976b/tool-results/bjzrmm4xt.txt

Preview (first 2KB):
60:want = (tb.parts(a, "ems") * pd.Series({k: v ** 2 for k, v in sdv.items()})[tb.parts(a, "ems").columns]).sum(axis=1)
108:print(pd.DataFrame({f"{k[0]} {'familiar' if k[1] else 'novel'}": tb.parts(AOV[(*k, "a")], "weights").loc["group"] for k in CELLS}).T.round(3).to_string())
110:print("\\nTask 3, novel, reading (a): expected mean squares (coefficients of the variance components)"); print(tb.parts(a, "ems").round(2).to_string())
111:print("Mean squares and degrees of freedom of the random terms:"); print(tb.parts(a, "random").T.round(3).to_string())
193:print("\\nDenominator of Group in reading (a), weights:", tb.parts(a, "weights").loc["group"].round(2).to_dict(), "; degrees of freedom", round(a.ddf["group"], 1), "(
203
######## 14
Group: F(1,4.00) = 0.067304, squared t of animal means 0.067304
Condition: F(3,12.00) = 4.992441, by hand F(3,12) = 4.992441

Unbalanced design (515 values, 92 sessions). Sum of squares against the difference in residuals between two least-squares fits:
               anova  two fits
group       0.402506  0.402506
pair        8.197313  8.197313
group:pair  0.161662  0.161662
sub         2.017519  2.017519
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/Every session simulated/,$p' $TMPDIR/A.out; sed -n '/## group-error-term/,$p' $TMPDIR/B2.out
```

```
Every session simulated once with its own fitted parameters and fitted again:
                    a+2    a+1    a-1    a-2    beta  kappa    lam
rank correlation  0.732  0.735  0.715  0.747   0.686  0.796  0.484
median true       0.018  0.032 -0.010 -0.002   6.281  0.064  0.046
median recovered  0.018  0.032 -0.005 -0.001   6.607  0.054  0.053
mean true         0.030  0.049  0.012  0.002  13.394 -1.226  0.718
mean recovered    0.036  0.062  0.020  0.005  15.761 -0.909  0.862
VALENCE: the fit used is more than 0.1 log units short of a heavier search in 0.9% of 528 sessions, at most 5.51
CUE: the fit used is more than 0.1 log units short of a heavier search in 2.1% of 528 sessions, at most 3.05
[68.9s]
######## group-error-term
Random terms: (a) ['sub', 'session', 'sub:pair', 'sub:pos', 'sub:pair:pos'] | (b) ['sub', 'session']
  no 3-way: ['sub', 'session', 'sub:pair', 'sub:pos']
  no monkey: ['session', 'sub:pair', 'sub:pos', 'sub:pair:pos']
  no monkey, no 3-way: ['session', 'sub:pair', 'sub:pos']
  session only: ['session']

Group with each set of random terms; (c) divides by the Session mean square of reading (a):
TkD novel: paper F(1,9) = 0.1
    (a) F(1,5) = 0.00, p = 0.96 | (b) F(1,5) = 0.00, p = 0.96 | (c) F(1,139) = 0.06, p = 0.81
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/## learning-readings/,/## 135/p' $TMPDIR/B.out | cut -c1-330
```

```
######## learning-readings
task                                              TkD                       TkN                                                                           TkS                       TkL
pair                                            -1v-2                     -1v-2                      0v-1                      0v-2                     -1v-2                     -1v-4
paper t (all, controls, VS)          (9.1, 6.9, 13.4)           (3.3, 2.3, 3.1)           (3.9, 2.9, 2.1)           (5.7, 3.5, 4.1)           (2.7, 3.3, 0.7)         (10.8, 5.2, 14.6)
(a) t                                 (5.7, 3.1, 7.9)           (3.5, 2.2, 2.8)           (5.5, 4.3, 2.9)           (4.3, 2.4, 4.0)           (4.1, 3.5, 2.0)         (10.6, 5.2, 15.6)
(a) p                        (0.0012, 0.0544, 0.0156)  (0.0124, 0.1188, 0.1072)  (0.0015, 0.0233, 0.1035)  (0.0051, 0.0966, 0.0576)  (0.0065, 0.0387, 0.1863)  (0.0001, 0.0354, 0.0041)
(a) outcome                      partially reproduced                reproduced      partially reproduced      partially reproduced                reproduced                reproduced
(b) t                                 (5.0, 3.0, 4.9)           (4.0, 2.4, 3.4)           (4.0, 3.0, 2.2)           (4.5, 2.5, 4.3)           (3.1, 3.1, 1.2)          (6.9, 3.1, 11.7)
(b) p                        (0.0024, 0.0589, 0.0395)  (0.0071, 0.0955, 0.0787)  (0.0071, 0.0566, 0.1619)  (0.0042, 0.0884, 0.0501)  (0.0218, 0.0534, 0.3538)   (0.001, 0.0878, 0.0072)
(b) outcome                      partially reproduced                reproduced                reproduced      partially reproduced      partially reproduced      partially reproduced

Median ratio between the t values and the printed ones (1 is equal): {'a': 1.34, 'b': 1.23}
[1.2s]

######## 74
TkS novel ; Bonferroni threshold 0.0083
       control      VS  deficit          Group F       p
pair                                                    
-1v-2   0.5322  0.5135   0.0186  F(1,4.8) = 8.95  
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/## 138/,/## 144/p' $TMPDIR/B.out | cut -c1-230; sed -n '/## 150/,$p' $TMPDIR/B.out| cut -c1-330; grep -n undefined $TMPDIR/B.out
PY=../../executed/taswell-2018/.venv/bin/python
python3 - <<'E'
import os
# minimal FIT for rate cells
s=open(os.environ['TMPDIR']+'/h.py').read()
s=s.replace("    elif k not in want: continue","    elif k=='14': s='FIT = tb.Fits(T)'\n    elif k not in want: continue")
open(os.environ['TMPDIR']+'/h2.py','w').write(s)
E
timeout 900 $PY $TMPDIR/h2.py 106,rate-robustness > $TMPDIR/D.out 2>&1; sed -n '/## rate-rob/,$p' $TMPDIR/D.out
```

```
######## 138
aborted  
reading (a), the six conditions of Figure 7 over tasks:
  blocks   group task  smallest_difference against  largest_p  holds  largest_p_monkey significant_monkey
   novel control  all              0.05116    1v-2        0.0   True           0.15423             3 of 5
   novel      VS  all              0.05271    1v-2        0.0   True           0.00005             5 of 5
familiar control  all              0.09231    1v-2        0.0   True           0.02378             5 of 5
familiar      VS  all              0.08207    1v-2        0.0   True           0.00058             5 of 5
reading (b), within each task:
  blocks   group task  smallest_difference against  largest_p  holds  largest_p_monkey significant_monkey
   novel control  TkD              0.05986    1v-2    0.00000   True           0.02820             5 of 5
   novel      VS  TkD              0.06184    1v-2    0.00000   True           0.00124             5 of 5
familiar control  TkD              0.10642    1v-2    0.00000   True           0.05746             4 of 5
familiar      VS  TkD              0.08866    1v-2    0.00005   True           0.17844             3 of 5
   novel control  TkN              0.01891    0v-2    1.00000  False           1.00000             3 of 9
   novel      VS  TkN              0.02090    0v-1    1.00000  False           1.00000             7 of 9
familiar control  TkN              0.04280    0v-2    0.47163  False           1.00000             3 of 9
familiar      VS  TkN              0.04182    0v-1    0.35862  False           1.00000             7 of 9
   novel control  TkS              0.03884    1v-1    0.00079   True           1.00000             1 of 5
   novel      VS  TkS              0.04515    2v-2    0.00000   True           0.00561             5 of 5
[... 216 more lines not kept]
```

**Agent**

Smallest differences in the pairwise table moved slightly from the earlier executed copy (0.05038 to 0.05116). My change shouldn't affect them, so I'm tracing the cause before going further.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/old && git show HEAD:./tokenbandit.py > $TMPDIR/old/oldtb.py
cat > $TMPDIR/cmp.py <<'E'
import sys,os; sys.path[:0]=['.',os.environ['TMPDIR']+'/old']
import tokenbandit as tb, oldtb as ob, pandas as pd, numpy as np
T=pd.read_pickle(os.environ['TMPDIR']+'/T.pkl')
S,O=tb.session_conditions(T),ob.session_conditions(T)
print(S.equals(O))
for f,g in((False,"control"),(True,"control")):
    print(tb.loss_loss_pairs(S,"aborted",f,g).round(5)); print(ob.loss_loss_pairs(O,"aborted",f,g).round(5))
d=S[(S.familiar==False)&(S.group=="control")&S.fig7.notna()]
print(d.groupby('session').size().value_counts(), d.groupby('session').fig7.nunique().value_counts())
w=d.pivot_table(index='session',columns='fig7',values='aborted'); print((w['-1v-2']-w['1v-2']).mean())
E
../../executed/taswell-2018/.venv/bin/python $TMPDIR/cmp.py; git log --oneline -3; diff <(python3 -c "
import json;print('\n'.join(''.join(c['source']) for c in json.load(open('$TMPDIR/orig.ipynb'))['cells']))") <(python3 -c "
import json;print('\n'.join(''.join(c['source']) for c in json.load(open('../../executed/taswell-2018/reproduce_taswell_2018.ipynb'))['cells']))") | head
```

```
True
      difference         t  p_bonf  p_monkey
1v-1     0.05691  10.58249     0.0   0.07684
1v-2     0.05116   9.55494     0.0   0.15423
2v-1     0.07805  14.57781     0.0   0.00454
2v-2     0.07413  13.78358     0.0   0.00817
2v1      0.10791  20.15446     0.0   0.00015
      difference         t  p_bonf
1v-1     0.05691  10.58249     0.0
1v-2     0.05116   9.55494     0.0
2v-1     0.07805  14.57781     0.0
2v-2     0.07413  13.78358     0.0
2v1      0.10791  20.15446     0.0
      difference         t  p_bonf  p_monkey
1v-1     0.09628  10.38596     0.0   0.01999
1v-2     0.09231   9.99835     0.0   0.02378
2v-1     0.10940  11.80042     0.0   0.00467
2v-2     0.12019  12.96455     0.0   0.00223
2v1      0.12567  13.55534     0.0   0.00141
      difference         t  p_bonf
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/cmp.py <<'E'
print('eig', end=' ')
Sx=pd.factorize(d.session)[0]; names=list(d.fig7.unique()); C=np.column_stack([(d.fig7==c).values.astype(float) for c in names])
X=C-np.array([np.bincount(Sx,x)/np.bincount(Sx) for x in C.T])[:,Sx].T
print(np.linalg.eigvalsh(X.T@X))
E
../../executed/taswell-2018/.venv/bin/python $TMPDIR/cmp.py | tail -2
python3 - <<'E'
p='tokenbandit.py'; s=open(p).read()
a='    G = np.linalg.pinv(X.T @ X)\n'; assert s.count(a)==1
s=s.replace(a,'    G = np.linalg.pinv(X.T @ X, rcond=1e-9, hermitian=True)   # rank k - 1: the default cutoff can keep the null direction\n')
open(p,'w').write(s)
import os
q=os.environ['TMPDIR']+'/patch.py'; t=open(q).read()
t=t.replace('''rep(138,\'\'\'def most(y''','''s=''.join(C[138]['source'])
C[138]['source']=s+\'\'\'
print("\\\\nCheck: with complete sessions the least-squares difference is the plain mean of the paired differences. Smallest gap between the two over all of the cases above in which every session has every condition:")
gap = []
for y in ("aborted", "share", "rt_leave", "rt_acquire"):
    for fam in (False, True):
        for g in ("control", "VS"):
            q = S[(S.familiar == fam) & (S.group == g) & S.fig7.notna()].pivot(index="session", columns="fig7", values=y).dropna()
            full = S[S.session.isin(q.index)]
            x = tb.loss_loss_pairs(full, y, fam, g).difference
            gap.append(np.abs(x - (q[["-1v-2"]].values - q[x.index]).mean()).max())
print("largest absolute gap", f"{max(gap):.1e}")\'\'\'
rep(138,\'\'\'def most(y''')
t=t.replace("Smallest gap between the two over all of the cases above in which every session has every condition:","Over the four measures, block types and groups, sessions with all six conditions:")
open(q,'w').write(t)
E
python3 $TMPDIR/patch.py
timeout 300 ../../executed/taswell-2018/.venv/bin/python $TMPDIR/h.py 132,138,150 > $TMPDIR/B3.out 2>&1; sed -n '/## 138/,$p' $TMPDIR/B3.out | cut -c1-170; date -u
```

```
eig [4.54747351e-13 2.94000000e+02 2.94000000e+02 2.94000000e+02
 2.94000000e+02 2.94000000e+02]
203
######## 138
aborted  
reading (a), the six conditions of Figure 7 over tasks:
  blocks   group task  smallest_difference against  largest_p  holds  largest_p_monkey significant_monkey
   novel control  all              0.05016    1v-2        0.0   True           0.15423             3 of 5
   novel      VS  all              0.05152    1v-2        0.0   True           0.00005             5 of 5
familiar control  all              0.09163    1v-2        0.0   True           0.02378             5 of 5
familiar      VS  all              0.08370    1v-2        0.0   True           0.00058             5 of 5
reading (b), within each task:
  blocks   group task  smallest_difference against  largest_p  holds  largest_p_monkey significant_monkey
   novel control  TkD              0.05962    1v-2    0.00000   True           0.02820             5 of 5
   novel      VS  TkD              0.06156    1v-2    0.00000   True           0.00124             5 of 5
familiar control  TkD              0.10642    1v-2    0.00000   True           0.05746             4 of 5
familiar      VS  TkD              0.08816    1v-2    0.00006   True           0.17844             3 of 5
   novel control  TkN              0.01931    0v-2    1.00000  False           1.00000             3 of 9
   novel      VS  TkN              0.02090    0v-1    1.00000  False           1.00000             7 of 9
familiar control  TkN              0.04280    0v-2    0.47163  False           1.00000             3 of 9
[... 120 more lines not kept]
```

**Agent**

The fix matches the hand calculation to 1e-13, and every verdict in both tables is unchanged. Next: the per-task CUE table, and the format for reader questions.

**Agent calls Bash**

```bash
(timeout 600 ../../executed/taswell-2018/.venv/bin/python - <<'E'
import re,os
s=open(os.environ['TMPDIR']+'/h2.py').read()
E
timeout 600 ../../executed/taswell-2018/.venv/bin/python $TMPDIR/h2.py 80,95 > $TMPDIR/E.out 2>&1; sed -n '/By task, 2/,$p' $TMPDIR/E.out) &
(cd ../..; grep -rn "questions/" tools/*.py | head; grep -h "^- claim\|^  claims\|^- claims" questions/*.yaml | sort | uniq -c | sort -rn | grep -v "claim: [a-z0-9-]*$" | head -8; grep -l "claims:" questions/*.yaml | head -3) & wait
```

```
tools/datasets.py:9:files in the repository (claims/, questions/, transcripts/, attempt branches, the paper store) are
tools/intake.py:248:        allowed = {claims_path, f"questions/{p}.yaml"}
tools/intake.py:299:            if x not in (claims_path, f"questions/{p}.yaml"):
tools/intake.py:309:        elif not (x.startswith(f"entries/{p}/") or x == f"questions/{p}.yaml" or x.startswith(f"questions/{p}/")):
tools/intake.py:312:        if not (authoring and (x.startswith(f"entries/{p}/") or x.startswith(f"questions/{p}/"))):
tools/migrate_paper_first.py:20:| questions/<folder>.yaml | questions/<key>.yaml | questions/<key>/<folder>.yaml |
tools/migrate_paper_first.py:165:            moves.append((f"questions/{folder}.yaml",
tools/migrate_paper_first.py:166:                          f"questions/{keys[doi]}/{folder}.yaml" if doi in several else f"questions/{keys[doi]}.yaml"))
tools/paper_records.py:14:    questions/<key>.yaml                   the author's questions on them
tools/paper_records.py:20:questions/<key>/<folder>.yaml, transcripts/<key>/<folder>/ and entries/<key>-<folder>/, one per dataset.
      1 - claim: structural-stack, z-drift-under-10um, unique-neurons-75909
By task, 2 vs. 1: CUE model minus behaviour (fraction correct) and p of Model vs. Behavior, reading (a) and (b), seed 0:
reading task  control      VS       F      p
      a  TkD  -0.0057 -0.0104  2.8127 0.1544
      a  TkN  -0.0035  0.0067  1.6391 0.2675
      a  TkS   0.0004  0.0020  8.9101 0.0306
      a  TkL  -0.0023  0.0067  0.4914 0.5219
      b  TkD  -0.0241 -0.0411 65.2923 0.0005
      b  TkN  -0.0133 -0.0031  1.1202 0.3386
      b  TkS   0.0016 -0.0144  0.3537 0.5779
[... 2 more lines not kept]
```

**Agent**

Now the conclusions, summary and README text.

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
def tail(i,t):
    s=''.join(C[i]['source']).rstrip(); assert s.startswith("**Result"),i; C[i]['source']=s+" "+t
def fill(name,t):
    for v in new.values():
        for c in v:
            if name in c['source']: c['source']=c['source'].replace(name,t.strip()); return
    raise KeyError(name)
fill("PLACEHOLDER_RECOVERY",'''For one set of parameters the medians over 40 sessions are 0.090 and 0.118 for the gain cues (true 0.10 and 0.15), 0.066 and 0.034 for
the loss cues (true 0.05 and 0.03), and 0.41 for kappa (true 0.20). When every session is simulated from its own fit, the rank correlation between the
learning rates put in and those recovered is 0.72 to 0.75, that of the inverse temperature 0.69 and that of lambda 0.48, and the mean recovered rates of the gain cues
are about a quarter too high (0.036 for 0.030 and 0.062 for 0.049). The learning rate of a single session is therefore uncertain, which
weakens every test on learning rates below, whether it finds a difference or not.''')
fill("PLACEHOLDER_GROUP",'''In readings (a) and (b) the denominator of Group is the Monkey mean square almost alone, with 5 or 4 degrees of freedom. The printed degrees of freedom of
Condition and of the learning rates are of the kind reading (a) gives, but those of Group are not, so the printed values do not support reading (a)
for Group. This is asked of a reader in `questions/taswell-2018.yaml`. Without Monkey as a random main effect the synthesized denominators have 31 to 107 degrees of freedom, and
in the familiar blocks of task 3 they come out at 33 or 32, where the paper prints 32. The other tasks do not match (51 for a printed 70, 74 for 31, 60 for 20, 31 for 40), and
Group is then not significant in task 3 (p = 0.29). No set tried gives an F near the printed 15.2 or 30.7. Tests against sessions, as in (c), give the paper's pattern of significance, but they take the
sessions of one animal as independent evidence about its group, so they do not support a statement about lesioned animals in general.''')
fill("PLACEHOLDER_LEARN",'''Reading (a) gives the paper's pattern for three claims and reading (b) for two. The printed t values do not settle the level either. Those of task 4 are nearly those of reading (a) (10.6, 5.2 and 15.6 against 10.8, 5.2 and 14.6), those of
0 vs. -1 nearly those of reading (b) (4.0, 3.0 and 2.2 against 3.9, 2.9 and 2.1), and over all of them the t values differ from the printed ones by a median factor of 1.34 in (a) and 1.23 in (b).
Reading (a) is kept for every claim. Choosing the better reading claim by claim would favour agreement with the paper. Every learning outcome that differs between the readings is marked as resting on this assumption.''')
fill("PLACEHOLDER_RATES",'''The rates of the main fit are about a third of the figure's for the +1 cue and a quarter to a half for the +2 cue, so the fit here is not the one the paper made, and the claims on learning rates are tested on another scale.
A parameter is at a bound in 123 of 528 sessions. The Group effect is absent in every run, over all cues (p from 0.053 to 0.94) and for the gain cues (0.069 to 0.96), also without those
sessions and on medians. The groups never differ by cue in task 3 (p at least 0.22). Two results do depend on the fit. The Task effect is significant in reading (a) without the sessions at a bound (p = 0.036), with a low bound on the inverse
temperature (0.014) and for the product of rate and temperature (0.0045). Group by Cue within the gain cues is significant in several runs, with the VS group lower for +2 and not for +1. An upper bound of 2
on the inverse temperature brings the rates near those of the figure at a median cost of 6.15 log units per session, and the Group effect is still absent. "Not reproduced" on these claims is
therefore weaker evidence against the paper than it would be with the paper's own fit. In reading (a) most of the denominator of Group is the Monkey by Task mean square
(weight 0.71), because one control has no task 4 and the mean over the four cues and tasks is not balanced, which gives about 20 degrees of freedom where the paper prints 5.''')
fill("PLACEHOLDER_DEPART",'''No conclusion on reaction times or aborted trials changes in reading (a). The Task effect on the time to the saccade in familiar blocks does not become significant (p = 0.056 to 0.135) and stays significant in novel
blocks (0.012 to 0.030). In choice accuracy the ANOVA results of tasks 1 and 2 are the same. The learning results of task 2 do depend on Sparkles. Without this animal reading (a) gives the paper's
pattern for 0 vs. -1 and for 0 vs. -2, and no longer for -1 vs. -2, where the controls become significant (p = 0.023). With three or four controls the division into significant and
not significant groups rests on single animals. The paper mentions no exclusion, so the outcomes keep all sessions. Two other departures are not tested here. Unfinished sessions are covered by the "full blocks"
variant of the ANOVAs, and the interval between cash-outs enters no analysis.''')
tail(54,"No other set of random terms tried above gives the printed F(1,70) = 15.2.")
tail(66,"Of the other sets of random terms tried above, those without a random Monkey main effect or with sessions only make Group significant (p = 0.022 and 0.0023), and none gives the printed F(1,31) = 30.7.")
tail(75,"Task 2, for which the paper reports no group effect, has a 2 vs. 1 deficit of the same size (0.062). The criterion is met, but as support for a deficit that is specific to two gains this is weak.")
tail(96,"Task by task, the fitted probabilities differ from behaviour in task 3 only (p = 0.031, by at most 0.002) and the simulated choices in task 1 only (p = 0.0005).")
rep(112,"**Result: not reproduced.** ","**Result: not reproduced.** ") if False else None
for i in (112,118,121,124): tail(i,"The rates are several times smaller than in Figure 6. How far this result rests on the fit is shown "+("in the next section." if i==124 else "after the task 3 claim."))
rep(109,"The outcome rests on the choice of reading (a).","The outcome rests on the choice of reading (a), and on the fit. Without the sessions at a bound the task effect is significant in reading (a) too (p = 0.036, in the section after the task 3 claim).")
tail(136,"In reading (a) the F of task is undefined for the share, as no positive error term can be formed.")
tail(139,"These p values use the residual error of `multcompare`, as the criterion asks, which leaves out how much the animals differ in their conditions. With the Monkey by Condition error the comparisons are significant in all cases except two of the five of the controls in novel blocks.")
tail(148,"The time to the saccade is on average within 3 ms of the bars of Figure 7C and 7D, and the time to acquisition 33 ms above them, so definition (i) is probably the paper's.")
tail(151,"The p values leave out how much the animals differ in their conditions. With the Monkey by Condition error, for the time to the saccade, four of five comparisons are significant for the controls in novel and five in familiar blocks, but none and one for the VS group.")
rep(188,"for a true 0.050), and the inverse temperature depends on its bound.","for a true 0.050), and the inverse temperature depends on its bound. The learning rates come out several times smaller than in Figure 6.")
rep(188,"(0.084 for","(0.066 for")
rep(188,'''- The ANOVA follows MATLAB's `anovan`, written again in Python. The paper does not list its random interactions, and its denominators for Group (70, 31, 20, 32 and 40)
  are not explained by the terms it describes.''','''- The ANOVA follows MATLAB's `anovan`, written again in Python and not compared with MATLAB's own output. The paper does not list its random interactions, and its denominators for Group (70, 31, 20, 32 and 40)
  are not explained by the terms it describes or by any other set tried.''')
rep(188,"- The learning correlation is taken on each animal's average curve, with session correlations shown.","- The learning correlation is taken on each animal's average curve, with session correlations shown. No single level gives the paper's pattern for all six claims.")
rep(188,"  paper, but not evenly over animals (27.0 to 78.7%).","  paper, but not evenly over animals (27.0 to 78.7%). These results are on a fit whose rates are several times smaller than the paper's, so they are weak evidence against it.\n- That the deficit is specific to two gains meets its criterion, on weak support. The overall effects it builds on are not found, and task 2 has a deficit of the same size.")
rep(188,"- Hold times are 315 to 420 ms in 40 sessions of Sparkles, where the paper gives 500 ms.","- Hold times are 315 to 420 ms in 40 sessions of Sparkles, all of this animal's sessions in tasks 1 and 2, where the paper gives 500 ms.")
E
python3 - <<'E'
import os
q=os.environ['TMPDIR']+'/patch.py'; t=open(q).read()
if 'text.py' not in t:
    t=t.replace("out=[]\nfor i,c in enumerate(C):","exec(open(os.environ['TMPDIR']+'/text.py').read())\nout=[]\nfor i,c in enumerate(C):")
    open(q,'w').write(t)
E
python3 $TMPDIR/patch.py && ! grep -n "PLACEHOLDER\|—\| rather " reproduce_taswell_2018.ipynb && grep -c "holds" reproduce_taswell_2018.ipynb
sed -n '/"ddf"\|sub:cue/p' /dev/null; cd ../..; python tools/entry.py check entries/taswell-2018 2>&1 | tail; date -u
```

```
203
4
0 error(s)
Fri Dec 25 04:53:37 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/taswell-2018 && python3 - <<'E'
import os
q=os.environ['TMPDIR']+'/text.py'; t=open(q).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("about a third of the figure's for the +1 cue and a quarter to a half for the +2 cue","a quarter to a half of the figure's for the gain cues")
r("(p at least 0.22)","(p at least 0.25)")
r("with the VS group lower for +2 and not for +1.","mainly because the VS group is lower for +2.")
open(q,'w').write(t)
E
python3 $TMPDIR/patch.py; cd ../..; python tools/entry.py all entries/taswell-2018 2>&1 | tail -8; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re,textwrap
P='attempts/taswell-2018-01.yaml'
import subprocess
a=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+P],text=True))
O={o['claim']:o for o in a['outcomes']}
def note(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
def sub(c,x,y):
    assert x in O[c]['notes'],(c,x); O[c]['notes']=O[c]['notes'].replace(x,y)
def dev(c,t): O[c]['deviations']=O[c].get('deviations',[])+[t]

# ANOVA wording: the printed denominators do not fit (a) for Group
old='The printed denominators fit reading (a) better than (b), but reading (a) does not give them exactly.'
for o in a['outcomes']:
    if 'deviations' in o:
        o['deviations']=[d.replace(old,'The printed denominators of Condition and of the interactions fit reading (a) better than (b), without being equal to it. Those of Group fit neither.') for d in o['deviations']]
        o['deviations']=[re.sub(r' Neither reading gives the (.*?) for Group\.$',r' Neither reading gives the \1 for Group.',d) for d in o['deviations']]

note('fig4-group-effect','Five other sets of random terms, not readings of the criterion, were tried to find the printed test. Without a random Monkey main effect Group has 51 denominator degrees of freedom and p = 0.29. None gives F(1,70) = 15.2. A question to a reader asks whether the criterion is right that the printed degrees of freedom support reading (a) for Group.'.replace('Five','Four'))
note('fig5-group-effect','Four other sets of random terms, not readings of the criterion, were tried to find the printed test. Without a random Monkey main effect Group has 74 denominator degrees of freedom and p = 0.022. None gives F(1,31) = 30.7. A question to a reader asks whether the criterion is right that the printed degrees of freedom support reading (a) for Group.')
for c,t in (('figs2-familiar-effects','60 (printed 20) and p = 0.21'),('figs3-familiar-effects','32 or 33 (printed 32) and p = 0.48'),('figs4-familiar-effects','31 (printed 40) and p = 0.050 to 0.052')):
    note(c,f'Without a random Monkey main effect, a variant, Group has denominator degrees of freedom of {t}. The error term of Group is asked of a reader.')
note('deficit-specific-to-gain-pairs','Task 2, without a group effect in the paper, has a 2 vs. 1 deficit of the same size (0.062). The criterion is met, but this is weak support for a deficit specific to two gains.')
for c in ('fig3-null-vs-minus1-learning','fig4-loss-loss-learning','fig5-loss-loss-learning'):
    note(c,'No single level gives the pattern of the paper for all six learning claims. Reading (a) gives it for three and reading (b) for two, and the printed t values are close to (a) in task 4 and to (b) for 0 vs. -1.')
note('fig3-loss-loss-learning','The result depends on Sparkles, whose sessions in this task all have short hold times. Without this animal the controls are significant in reading (a) (p = 0.023) and not in (b) (p = 0.085).')
note('fig3-null-vs-minus1-learning','Without Sparkles, whose sessions in this task all have short hold times, reading (a) gives the pattern of the paper (all p = 0.0040, controls 0.067, VS 0.10).')
note('fig3-null-vs-minus2-learning','Without Sparkles, whose sessions in this task all have short hold times, readings (a) and (b) give the pattern of the paper (controls p = 0.016 and 0.034, VS 0.058 and 0.050).')
note('fig6ab-cue-matches-behavior','Task by task, fitted probabilities differ from behaviour in task 3 only (p = 0.031, by at most 0.002) and simulated choices in task 1 only (p = 0.0005).')
scale='The learning rates are a quarter to a half of those in Figure 6C for the gain cues, so the fit is not the one the paper made. A parameter is at a bound in 123 of 528 sessions.'
note('fig6c-lower-learning-rates-vs',scale+' Group stays absent without those sessions (p = 0.42 in (a), 0.090 in (b)), on medians (p = 0.61) and with an inverse temperature of at most 5 or 2. The outcome is weaker evidence against the paper than it would be with the fit of the paper.')
note('fig6c-gain-cue-learning-rates',scale+' Group stays absent without those sessions (p = 0.55 in (a), 0.17 in (b)), on medians (p = 0.80) and with an inverse temperature of at most 5 or 2. The outcome is weaker evidence against the paper than it would be with the fit of the paper.')
note('fig6d-task3-group-by-cue','The learning rates are also well below those of Figure 6D for the gain cues. The interaction stays absent without the sessions at a bound (p = 0.54) and with an inverse temperature of at most 5 or 2 (p at least 0.25). The outcome is weaker evidence against the paper than it would be with the fit of the paper.')
note('fig6c-loss-cue-learning-rates',scale+' The interaction stays absent without those sessions (p = 0.27 in (a), 0.20 in (b)).')
note('fig6c-learning-rates-by-cue-and-task','The task effect also depends on the fit. In reading (a) it is significant without the 123 sessions that have a parameter at a bound (p = 0.036) and with an inverse temperature of at most 2 (p = 0.014).')
note('fig6c-no-group-interactions',scale)
for c in ('fig6c-gain-cue-learning-rates','fig6c-loss-cue-learning-rates','inverse-temperature-by-task-not-group'):
    dev(c,'In reading (a) Group has 18 to 20 synthesized denominator degrees of freedom, where the paper prints 5, which reading (b) gives. The cause is that one control has no task 4, which gives the Monkey by Task mean square most of the weight.')
sub('fig7ab-loss-loss-most-aborted','with every corrected p below 0.0001.','with every corrected p below 0.0001. With the Monkey by Condition error, which multcompare does not use, the comparisons hold in all cases except two of the five of the controls in novel blocks.')
sub('fig7cd-loss-loss-slowest','with every corrected p below 0.0001.','with every corrected p below 0.0001. With the Monkey by Condition error, which multcompare does not use, for the time to the saccade, four of five comparisons hold for the controls in novel and all five in familiar blocks, but none and one for the VS group.')
for c in ('fig7ab-loss-loss-most-aborted','fig7cd-loss-loss-slowest'):
    dev(c,'The p values follow multcompare, as the criterion asks, on the residual error of the ANOVA. That error leaves out how much the animals differ in their conditions. The test with the Monkey by Condition error is shown as a variant.')
note('fig7ab-aborts-by-condition-and-task','In reading (a) the F of task is undefined for the share, as no positive error term can be formed. A question to a reader asks whether the criterion should name the share.')
note('fig7-loss-loss-aborts-familiar-higher','Without the 40 sessions with short hold times the fraction gives p = 0.90 and 0.55. A question to a reader asks whether the criterion should name the share.')
note('fig7cd-rt-by-condition-and-task','The time to the saccade is within 3 ms of the bars of Figure 7C and 7D on average, the time to acquisition 33 ms above them, which supports the first definition. Without the 40 sessions with short hold times, all of Sparkles, and without images acquired within 80 ms, the task effect keeps its division (novel p = 0.018 to 0.030, familiar 0.065 to 0.13).')

F=a['findings']
assert '40 sessions of the control Sparkles' in F[3]['statement']
F[3]['statement']=F[3]['statement'].rstrip()+' The 40 are all the sessions of this animal in the two tasks, so leaving them out takes the animal out of both.'
i=[k for k,f in enumerate(F) if 'denominators for Group of 70' in f['statement']][0]
F[i]['statement']=F[i]['statement'].rstrip()+' Four other sets of random terms were tried and none gives the printed values for all tasks. Leaving out the random main effect of Monkey gives 32 or 33 in the familiar blocks of task 3, where 32 is printed.'
i=[k for k,f in enumerate(F) if f['statement'].startswith('Which optimizer')][0]
F[i]['statement']=F[i]['statement'].rstrip()+' The learning rates found here are a quarter to a half of those in Figure 6C for the gain cues, and a parameter ends at a bound in 123 of 528 sessions. What were the fitted inverse temperatures?'

v={}
for l in open('transcripts/taswell-2018/verifier-1-report.md'):
    m=re.match(r'\| ([\w-]+) \| (\w+)(.*?)\| (.*) \|$',l)
    if m and m[1] in O:
        q=m[3].strip(' ,'); v[m[1]]=(m[2],(f'Reproduced under {q}. ' if q and m[2]=='reproduced' else f'Partially reproduced, {q}. ' if q else '')+m[4])
R={}
ch='No change of outcome. '
R['fig3-null-vs-minus1-learning']='''Outcome kept, disagreement recorded. The verifier takes the best outcome among the readings, by a rule it made in the absence of the protocol. The protocol asks for the outcome all readings give of an open method detail, or, when they differ, for one adopted reading, marked as an assumption. Reading (a) is adopted for all the learning claims alike, and here it gives a partial reproduction. A new table shows both readings of the six claims beside the printed t values, which are close to (b) for this claim and to (a) in task 4. The result without Sparkles, which would change it, is shown and noted.'''
R['figs5-other-fits-unbiased']='''Outcome kept, disagreement recorded. The verifier takes the best outcome among the readings, by a rule it made in the absence of the protocol. Under the protocol one reading is adopted when they differ, here the fitted probabilities of Eq. 2, reading (a), as for fig6ab-cue-matches-behavior. Taking (b) here and (a) there would favour agreement claim by claim. The notes already say that (b) gives a partial reproduction in four of five seeds and that the bias of CUE is at most 0.003.'''
grp='A new section shows the weights and expected mean squares of the denominator of Group and the result with four other sets of random terms. None gives the printed test. The point that the criterion misreads the printed degrees of freedom of Group is asked of a reader in questions/taswell-2018.yaml. '
R['fig4-group-effect']=grp+'The outcome stays on readings (a) and (b).'
R['fig5-group-effect']=R['fig4-group-effect']
for c in ('figs2-familiar-effects','figs3-familiar-effects','figs4-familiar-effects'): R[c]=R['fig4-group-effect']
for c in ('fig2-loss-loss-learning','fig3-loss-loss-learning','fig3-null-vs-minus2-learning','fig4-loss-loss-learning','fig5-loss-loss-learning'):
    R[c]=ch+'A new table shows the six learning claims under both readings beside the printed t values, and says that no single level gives the pattern of the paper for all.'
for c in ('fig3-loss-loss-learning','fig3-null-vs-minus2-learning'): R[c]+=' The dependence on Sparkles, whose sessions in this task all have short hold times, is tested and noted.'
R['deficit-specific-to-gain-pairs']=ch+'The conclusion and the notes now say that the criterion is met on weak support. The cell also prints the two overall group effects and the deficits of task 2.'
R['zero-token-loss-choices']=ch+'The variant that counts null cue choices was already shown and noted, and is a question for the authors of the paper.'
R['figs5-valence-overpredicts-task3']='No change.'
R['fig6ab-cue-matches-behavior']=ch+'The cell now prints the comparison task by task under both readings, and the conclusion names it.'
rate='A new section compares the learning rates with Figure 6C and 6D, says that the scales differ, and repeats the group tests without sessions at a bound, on medians, with a lower bound on the inverse temperature and on the product of rate and temperature. '
for c in ('fig6c-lower-learning-rates-vs','fig6c-gain-cue-learning-rates','fig6d-task3-group-by-cue'): R[c]=rate+'The outcome holds in all of them, and the notes say that it is weaker evidence against the paper than it looks.'
R['fig6c-loss-cue-learning-rates']=rate+'The outcome holds in reading (a) in all of them.'
R['fig6c-learning-rates-by-cue-and-task']=rate+'The task effect turns out to depend on the fit in reading (a), which is noted. The outcome stays on the main fit.'
R['fig6c-no-group-interactions']=rate+'The outcome is unchanged.'
R['bic-prefers-cue-model']=ch+'The notes already gave the value of the single descent (47%). The difference in scale from the fit of the paper is now shown in the notebook and the summary.'
R['inverse-temperature-by-task-not-group']=ch+'The degrees of freedom of Group in reading (a) are now explained and recorded as a deviation. The dependence on the bound was already the stated assumption.'
R['fig7ab-aborts-by-condition-and-task']=ch+'All bars of Figure 7A and 7B are now compared with both measures, and they match the share. The verdict on the share in reading (a), which counted an undefined F as a failure, now says undefined. Whether the criterion should name the share is asked of a reader.'
R['fig7-loss-loss-aborts-familiar-higher']=ch+'All bars of Figure 7A and 7B are now compared with both measures, and they match the share. The share was already shown as a variant that would reproduce the claim in reading (b). Whether the criterion should name it is asked of a reader.'
pair='The pairwise tests now also give p values with the Monkey by Condition error, as a variant. While adding it the author found an error the report does not mention. The pseudo-inverse in loss_loss_pairs kept a direction with an eigenvalue of zero, which shifted the differences by up to about 3%. It is fixed and checked against plain paired means, and no verdict changed.'
R['fig7ab-loss-loss-most-aborted']=pair; R['fig7cd-loss-loss-slowest']=pair
R['fig7cd-rt-by-condition-and-task']=ch+'The tests are repeated without the short-hold sessions of Sparkles, without images acquired within 80 ms, and without both. The division stays the same. The reaction times are also compared with the bars of Figure 7C and 7D.'
R['fig7cd-rt-no-group-effect']=ch+'The tests are repeated without the short-hold sessions of Sparkles and without images acquired within 80 ms, with the same result in reading (a).'
R['fig7ab-aborts-no-group-effect']=ch+'The tests are repeated without the short-hold sessions of Sparkles, with the same result in reading (a).'
for c in ('fig2-no-group-difference','fig3-no-group-difference'): R[c]=ch+'The denominator of Group is now shown, with other sets of random terms, and the test is repeated without the short-hold sessions of Sparkles. The absence holds in all of them.'
for c in ('fig2-condition-effect','fig3-condition-effect'): R[c]=ch+'The test is repeated without the short-hold sessions of Sparkles, with the same result.'
res=[]
for o in a['outcomes']:
    c=o['claim']; oc,why=v[c]
    res.append(dict(claim=c,agrees=oc==o['outcome'],outcome=oc,reason=why,response=R.get(c,'No change.')))
a['verifications']=[dict(date='2026-12-25',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module, the claims file and the paper. The verifier had no copy of docs/protocol.md and gave each claim the best outcome among the readings its criterion leaves open. Its report is transcripts/taswell-2018/verifier-1-report.md.',results=res)]
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
def st(d,x):
    return d.represent_scalar('tag:yaml.org,2002:str',x)
D.add_representer(str,st)
out=yaml.dump(a,Dumper=D,sort_keys=False,allow_unicode=True,width=104)
open(P,'w').write(out)
assert yaml.safe_load(out)==a
print([ (r['claim'],r['outcome']) for r in res if not r['agrees']], '—' in out, ' rather ' in out)
import collections; print(collections.Counter(o['outcome'] for o in a['outcomes']))
q='''# Questions from attempt taswell-2018-01 (author-revise-1, 2026-12-25) about the claims file
# claims/taswell-2018.yaml. Each is asked under docs/protocol.md, Author, step 1.6, and "Hand over for
# verification". The round-1 verifier reported both, and the attempt tests the claims as the file
# has them.
paper: doi:10.1073/pnas.1809833115
questions:
'''
def Q(claim,question,passage,why):
    w=lambda k,t: textwrap.fill(f'{k}: >-',100)+'\n'+textwrap.fill(' '.join(t.split()),96,initial_indent='      ',subsequent_indent='      ',break_on_hyphens=False)+'\n'
    return f'- claim: {claim}\n  asked: 2026-12-25\n'+''.join('  '+w(k,t) for k,t in (('question',question),('passage',passage),('why',why)))
q+=Q('fig4-group-effect','''The criterion says that the printed degrees of freedom support reading (a), random interactions of Monkey with the other factors and synthesized
denominators. For the Group effect the paper prints 70 denominator degrees of freedom, and readings (a) and (b) both give 5 with seven animals. Does the statement hold only for the effects of Condition
and the interactions, and should the criterion name a further reading for the error term of Group, such as the variance between sessions? The same question applies to fig5-group-effect (31 printed, 4
expected), figs2-familiar-effects (20, 5), figs3-familiar-effects (32, 5) and figs4-familiar-effects (40, 4), whose criteria have the same sentence.''',
'''Results, Stochastic RL, paragraph 2 - "there was an overall effect of group [Group; F(1,70) = 15.2, P < 0.001]". Results, Deterministic RL with a Large Loss, paragraph 2 - "There was also a main effect of
group [Group; F(1,31) = 30.7, P < 0.001]". SI Appendix, text under Figures S2, S3 and S4 - F(1,20) = 7.8, F(1,32) = 8.2 and F(1,40) = 6.1. Methods, Statistics - "Monkey and session were included as
random effects with session nested under monkey."''',
'''In both readings of the criterion Group is not significant in any of the five cases (p = 0.71, 0.50, 0.30, 0.46 and 0.46). Tested against the variance between sessions it is significant in all five
(p = 0.046, 0.0008, 0.002, 0.025 and 0.022), which would reproduce the five claims, though with sessions in place of animals as the independent units.''')
q+=Q('fig7-loss-loss-aborts-familiar-higher','''The criterion takes the measure from the legend of Figure 7, the fraction of trials with fixation held on which no option was selected. The bars of Figure 7A and 7B, and of Figure
S6A and S6B, look like another quantity, each condition's share of a session's aborted trials. Should the criterion name the share as a reading? The same question applies to fig7ab-aborts-by-condition-and-task,
fig7ab-loss-loss-most-aborted and fig7ab-aborts-no-group-effect, which use the same measure.''',
'''Figure 7 legend - "Errors indicate the fraction of trials where the animals held initial fixation, but then failed to select one of the choice options." The axis of Figures 7A, 7B, S6A and S6B reads "Errors per
condition", and the ten bars of each group in Figure S6A add up to about 1, as shares do. Results, Aborted Trials and Reaction Times, paragraph 1 - "The number of aborted trials was also larger in the familiar than novel tasks in
the -1 vs. -2 condition [Novel vs. Familiar, F(1,5) = 8.95, P = 0.031]", and for task "F(3,23) = 4,653.0".''',
'''The bars of Figure 7A and 7B differ from the shares in the data by 0.0014 on average and from the fractions by 0.042. With the fraction the claim is not reproduced (p = 0.71 in reading (a) and 0.26 in (b)). With the
share it would be in reading (b) (p = 0.020), and is undefined in (a). A share also has a task effect by construction, since task 2 has ten conditions and the others six, which bears on fig7ab-aborts-by-condition-and-task.''')
open('questions/taswell-2018.yaml','w').write(q); yaml.safe_load(q)
E
python3 $TMPDIR/rec.py; cat questions/taswell-2018.yaml | head -30; git diff --stat; sed -n 1,30p attempts/taswell-2018-01.yaml
```

```
203
Installed kernelspec registry-taswell-2018 in executed/taswell-2018/.venv/share/jupyter/kernels/registry-taswell-2018
0 error(s)
pass  reproduce_taswell_2018.ipynb  (912 s)
Fri Dec 25 05:09:12 UTC 2026
```

```
[('fig3-null-vs-minus1-learning', 'reproduced'), ('figs5-other-fits-unbiased', 'partially_reproduced')] False False
Counter({'reproduced': 31, 'partially_reproduced': 12, 'not_reproduced': 10})
# Questions from attempt taswell-2018-01 (author-revise-1, 2026-12-25) about the claims file
# claims/taswell-2018.yaml. Each is asked under docs/protocol.md, Author, step 1.6, and "Hand over for
# verification". The round-1 verifier reported both, and the attempt tests the claims as the file
# has them.
paper: doi:10.1073/pnas.1809833115
questions:
- claim: fig4-group-effect
  asked: 2026-12-25
  question: >-
      The criterion says that the printed degrees of freedom support reading (a), random
      interactions of Monkey with the other factors and synthesized denominators. For the Group
      effect the paper prints 70 denominator degrees of freedom, and readings (a) and (b) both
      give 5 with seven animals. Does the statement hold only for the effects of Condition and
      the interactions, and should the criterion name a further reading for the error term of
      Group, such as the variance between sessions? The same question applies to
      fig5-group-effect (31 printed, 4 expected), figs2-familiar-effects (20, 5),
      figs3-familiar-effects (32, 5) and figs4-familiar-effects (40, 4), whose criteria have the
      same sentence.
[... 46 more lines not kept]
```

**Agent**

The full run passed. I'll compare every output with the previous run and check the record.

**Agent calls Bash**

```bash
sed -i "s/    id: 002098/    id: \"002098\"/" attempts/taswell-2018-01.yaml
python3 - <<'E'
import os
q=os.environ['TMPDIR']+'/rec.py'; t=open(q).read()
a="which shifted the differences by up to about 3%."; assert a in t
t=t.replace(a,"which shifted the differences by up to 0.002 in the aborted fraction and 0.6 ms in the reaction times.")
t=t.replace("open(P,'w').write(out)","out=out.replace('    id: 002098\\n','    id: \"002098\"\\n',1)\nopen(P,'w').write(out)")
open(q,'w').write(t)
E
python3 $TMPDIR/rec.py
python3 $TMPDIR/dump.py executed/taswell-2018/reproduce_taswell_2018.ipynb > $TMPDIR/nb2.txt
diff <(sed 's/^##### \[[0-9]*\]/#####/; s/[0-9]* s$//' $TMPDIR/nb.txt) <(sed 's/^##### \[[0-9]*\]/#####/; s/[0-9]* s$//' $TMPDIR/nb2.txt) | grep '^<' | cut -c1-200
grep -n "Traceback\|Run time" $TMPDIR/nb2.txt; grep -c PLACEHOLDER $TMPDIR/nb2.txt; python tools/entry.py check entries/taswell-2018 | tail -3
```

**Agent calls Bash**

```bash
grep -n "By task, 2 vs. 1: CUE" -A12 $TMPDIR/nb2.txt | tail -11; grep -n "Every session simulated once" -A8 $TMPDIR/nb2.txt; grep -n "p values of the group tests" -A24 $TMPDIR/nb2.txt | tail -22; grep -n "^Median log likelihood lost" $TMPDIR/nb2.txt; grep -n "Mean absolute distance\|mean absolute distance\|largest absolute gap" $TMPDIR/nb2.txt
```

```
[('fig3-null-vs-minus1-learning', 'reproduced'), ('figs5-other-fits-unbiased', 'partially_reproduced')] False False
Counter({'reproduced': 31, 'partially_reproduced': 12, 'not_reproduced': 10})
< --- out
< 
< rng = np.random.default_rng(tb.seed("fit-check"))
< out = []
< for i in range(40):                       # simulate choices on recorded task 1 sessions, then fit
<     L, R, _, _, new, amap, bidx = FIT.arrays["CUE"][i]
<     v, last, k, ch, rew = np.zeros(5), {}, 0, np.zeros(len(L), int), np.zeros(len(L))
<     val = [2, 1, 0, -1, -2]
<     for j in range(len(L)):
<         if new[j]: v[:], last, k = 0, {}, 0
<         k += 1
<         h = [true[5] * np.exp(-true[6] * (k - last[c, x])) if (c, x) in last else 0 for c, x in ((L[j], 0), (R[j], 1))]
<         ch[j] = rng.random() < 1 / (1 + np.exp(-true[4] * (v[R[j]] - v[L[j]] + h[1] - h[0])))
<         c = R[j] if ch[j] else L[j]; rew[j] = val[c]; last[c, ch[j]] = k
<         v[c] += true[amap[c]] * (rew[j] - v[c])
<     out.append(tb.fit_session((L, R, ch, rew, new, amap, bidx), "CUE", rng)[0])
< print("\nTrue parameters  ", dict(zip(["a+2", "a+1", "a-1", "a-2", "beta", "kappa", "lam"], true.tolist())))
< print("Median recovered ", dict(zip(["a+2", "a+1", "a-1", "a-2", "beta", "kappa", "lam"], np.median(out, axis=0).round(3).tolist())))
[... 117 more lines not kept]
```

```
2268---- out
2269-reading task  control      VS       F      p
2270-      a  TkD  -0.0057 -0.0104  2.8127 0.1544
2271-      a  TkN  -0.0035  0.0067  1.6391 0.2675
2272-      a  TkS   0.0004  0.0020  8.9101 0.0306
2273-      a  TkL  -0.0023  0.0067  0.4914 0.5219
2274-      b  TkD  -0.0241 -0.0411 65.2923 0.0005
2275-      b  TkN  -0.0133 -0.0031  1.1202 0.3386
2276-      b  TkS   0.0016 -0.0144  0.3537 0.5779
2277-      b  TkL  -0.0350 -0.0197  6.0567 0.0696
2278-
504:print("Every session simulated once with its own fitted parameters and fitted again:")
505-print(pd.DataFrame({"rank correlation": {n: stats.spearmanr(own[n], r[n]).statistic for n in names}, "median true": own[names].median(), "median recovered": r.median(),
506-                    "mean true": own[names].mean(), "mean recovered": r.mean()}).T.round(3).to_string())
507-
508-sd = tb.seed("fit-check")
509-for m in ("VALENCE", "CUE"):
510-    dn = FIT.fit(m, sd)[0].nll - FIT.fit(m, sd, (200, 20, 10))[0].nll
511-    print(f"{m}: the fit used is more than 0.1 log units short of a heavier search in {100 * (dn > .1).mean():.1f}% of {len(dn)} sessions, at most {dn.max():.2f}")
512---- out
[... 39 more lines not kept]
```

**Agent**

All other outputs match the previous run exactly. That leaves the README and one correction to the size of the bug's effect.

**Agent calls Bash**

```bash
sed -i 's/and 0.6 ms in the reaction times/and 0.8 ms in the reaction times/' $TMPDIR/rec.py && python3 $TMPDIR/rec.py
python3 - <<'E'
p='entries/taswell-2018/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("as it is for a random Monkey factor. The attempt record,","as it is for a random Monkey factor.\nThe degrees of freedom the paper prints for these effects do not fit that test, nor any of the other sets of random terms tried. The learning rates of the fitted models are a quarter\nto a half of those in Figure 6C for the gain cues, so the claims on learning rates that fail here are weak evidence against the paper. The attempt record,")
r("- Methods: the ANOVA against hand calculation on balanced synthetic data; the model fits on simulated sessions with known parameters and against a heavier search.",
"- Methods: the ANOVA against hand calculation on balanced synthetic data, and on an unbalanced design against explicit model comparisons and simulated data; it was not compared with\n  output of MATLAB. The model fits on simulated sessions with known parameters, where recovery is only fair, and against a heavier search.\n- Sensitivity: reaction times, aborted trials and accuracy without the sessions of one animal with short hold times; learning rates without fits at a bound, on medians and with other bounds.")
r("It takes about 17 minutes","It takes about 15 minutes")
open(p,'w').write(s)
E
python tools/entry.py check entries/taswell-2018 | tail -2; python tools/entry.py all entries/taswell-2018 > $TMPDIR/all.txt 2>&1 & sleep 40; tail -4 $TMPDIR/all.txt; git status --short; date -u; grep -c " — \|\brather\b" entries/taswell-2018/README.md attempts/taswell-2018-01.yaml questions/taswell-2018.yaml; grep -n "tolerance\|assumed: " attempts/taswell-2018-01.yaml | wc -l
```

```
[('fig3-null-vs-minus1-learning', 'reproduced'), ('figs5-other-fits-unbiased', 'partially_reproduced')] False False
Counter({'reproduced': 31, 'partially_reproduced': 12, 'not_reproduced': 10})
0 error(s)
Installed kernelspec registry-taswell-2018 in executed/taswell-2018/.venv/share/jupyter/kernels/registry-taswell-2018
 M attempts/taswell-2018-01.yaml
 M entries/taswell-2018/README.md
 M entries/taswell-2018/reproduce_taswell_2018.ipynb
 M entries/taswell-2018/tokenbandit.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? questions/taswell-2018.yaml
?? scripts
[... 6 more lines not kept]
```

**Agent**

The README counts as part of the entry's hash, so its edit triggers a real run. I'll check whether the backgrounded one survived, then let a single run finish in the foreground.

**Agent calls Bash**

```bash
pgrep -af "entry.py|nbconvert|ipykernel" | cut -c1-150; cat $TMPDIR/all.txt; ls -la --time-sort=yes executed/taswell-2018 2>/dev/null | head; date -u; python tools/entry.py all entries/taswell-2018 2>&1 | tail -4; date -u
```

```
2 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/snapshot-bash-uvcdefwqzorv.sh 2>/dev/null || true && export TMPDIR=/
Installed kernelspec registry-taswell-2018 in executed/taswell-2018/.venv/share/jupyter/kernels/registry-taswell-2018
Fri Dec 25 05:10:38 UTC 2026
Installed kernelspec registry-taswell-2018 in executed/taswell-2018/.venv/share/jupyter/kernels/registry-taswell-2018
0 error(s)
pass  reproduce_taswell_2018.ipynb  (910 s)
Fri Dec 25 05:25:58 UTC 2026
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/taswell-2018/reproduce_taswell_2018.ipynb > $TMPDIR/nb3.txt; diff $TMPDIR/nb2.txt $TMPDIR/nb3.txt | grep '^[<>]' | head
python tools/entry.py all entries/taswell-2018 2>&1 | tail -3
python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/taswell-2018-01.yaml')); r=a['verifications'][0]['results']
print(len(a['outcomes']),len(r),sum(x['agrees'] for x in r),a['datasets'][0]['id'],len(a['findings']))
E
git status --short | grep -v '^?? \.'; git log --oneline -1 -- scripts; ls -la scripts | head -3
```

```
< --- out
< 
> --- out
> 
< 
< --- out
0 error(s)
pass  reproduce_taswell_2018.ipynb  (910 s, reused)
reused the executed copies of 2026-12-25 05:25 UTC: nothing the run reads has changed since (hash 4ae379787fed). Nothing was executed and no environment was built; --fresh runs it again.
53 53 51 002098 16
 M attempts/taswell-2018-01.yaml
 M entries/taswell-2018/README.md
 M entries/taswell-2018/reproduce_taswell_2018.ipynb
 M entries/taswell-2018/tokenbandit.py
?? questions/taswell-2018.yaml
?? scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 25 04:18 scripts
```

**Agent**

The round 1 revision is finished. No outcome changed: 31 claims are reproduced, 12 partially reproduced, 10 not reproduced and none blocked. The entry passes its check, and the full run took about 15 minutes. Nothing is committed.

## Outcomes
The verifier agreed on 51 of 53 claims. I kept the other two and recorded the disagreement. Without a copy of the protocol, it gave each claim the best outcome among the open readings. The protocol asks for one adopted reading, marked as an assumption.
- **`fig3-null-vs-minus1-learning`** stays partially reproduced; the verifier would say reproduced.
- **`figs5-other-fits-unbiased`** stays not reproduced; the verifier would say partially reproduced.

## Corrected
- **A bug the report did not mention:** the pairwise comparisons of aborted trials and reaction times had a numerical error. It shifted differences by up to 0.002 in the aborted fraction and 0.8 ms. It is fixed and checked against plain paired means, and no verdict changed.
- **Undefined test:** one that was scored as a failure now says "undefined".
- **Parameter recovery:** the check now respects the zero-token floor, and the notebook says recovery is only fair.

## Added
- **Group error term:** I tried four other sets of random terms, and none gives the printed tests.
- **Learning claims:** a table shows both readings beside the printed t values. No single reading fits all six claims.
- **Learning rates:** those for the gain cues are a quarter to a half of the paper's. The group effect stays absent in every variant, but these failures are now described as weak evidence against the paper.
- **Figure 7 aborts:** the bars match each condition's share of a session's aborts, not the fraction of trials the legend describes.
- **Sparkles:** all this animal's sessions in tasks 1 and 2 had short hold times. Leaving them out changes the group pattern of three task 2 learning claims; this is noted, and the outcomes keep all sessions.
- **Other output:** raw trials beside derived values, an unbalanced ANOVA check, pairwise tests that allow for differences between animals, and the CUE model comparison by task.

`questions/taswell-2018.yaml` asks a reader two things: whether the printed degrees of freedom support the criterion's Group test, and whether the abort criterion should name the share.

## Not done
- **MATLAB:** there was no comparison with its own `anovan` output, because MATLAB is not available here.
- **Cash-out interval:** not tested, because no analysis uses it.
- **Short sessions:** covered only by the existing variant that drops unfinished blocks.

## End of run

50 turns, 47 minutes, $5.19 at API prices, result: success.
