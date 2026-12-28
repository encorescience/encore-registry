# chu-2014 · author-revise-2 · run 51012163410

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/chu-2014 transcripts/chu-2014 paper questions | head -80; cat transcripts/chu-2014/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d93b0aa-6dd5-4340-a012-df955c48ab30/tool-results/bzy085yux.txt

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
Tue Dec 22 08:47:25 UTC 2026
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
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,330p docs/protocol.md
```

```
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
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
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,800p docs/protocol.md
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
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep -i chu; ls -d claims/chu* executed/chu* summaries/chu* transcripts/chu*; ls transcripts/chu-2014; cat questions/chu-2014.yaml; cat entries/chu-2014/README.md entries/chu-2014/entry.yaml; wc entries/chu-2014/*
```

```
chu-2014-01.yaml
churchland-2010-01.yaml
churchland-2010-02.yaml
churchland-2010-03.yaml
churchland-2010-04.yaml
churchland-2012-01.yaml
churchland-2012-02.yaml
schuck-2016-01.yaml
claims/chu-2014.yaml
claims/churchland-2010
claims/churchland-2012.yaml
executed/chu-2014
summaries/churchland-2010-01.md
summaries/churchland-2010-02.md
summaries/churchland-2010-03.md
summaries/churchland-2010-04.md
summaries/churchland-2012-01.md
summaries/churchland-2012-02.md
transcripts/chu-2014
transcripts/churchland-2010
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/chu-2014-01.yaml; sed -n 1,560p attempts/chu-2014-01.yaml
```

**Agent calls Bash**

```bash
sed -n 560,1300p attempts/chu-2014-01.yaml
```

```
<persisted-output>
Output too large (44.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d93b0aa-6dd5-4340-a012-df955c48ab30/tool-results/bnc5jgb7v.txt

Preview (first 2KB):
    their log does not exist.
- claim: strf-sta-beats-energy
  outcome: blocked
  blocked_by: data_missing
  notes: Receptive field energy needs the STAs and STCs. The spikes of the checkerboard block are not
    deposited, and the files hold only the STA similarity. The paper names no other deposit than crcns.org.
- claim: orientation-sf-alone
  outcome: blocked
  blocked_by: data_missing
  notes: The files hold one similarity over spatial frequency, phase and orientation together. The responses
    that would give each alone, or the spikes of that block, are not deposited. The paper names no other
    deposit than crcns.org.
- claim: table1-single-factor-betas
  outcome: not_reproduced
  notebook: reproduce_chu_2014.ipynb
  output: claim:table1-single-factor-betas
[... 27 more lines not kept]
```

```
<persisted-output>
Output too large (36KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6d93b0aa-6dd5-4340-a012-df955c48ab30/tool-results/bnkitgxvb.txt

Preview (first 2KB):
 1436 14373 90650 attempts/chu-2014-01.yaml
schema_version: 3
id: chu-2014-01
datasets:
- archive: crcns
  id: pvc-5
  version: unversioned
  doi: 10.6080/K0J1012K
  relation: primary
paper: doi:10.1016/j.visres.2014.01.008
date: 2026-12-22
entry: chu-2014
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1300,2200p attempts/chu-2014-01.yaml; cat transcripts/chu-2014/author-revise-1-report.md; ls -la executed/chu-2014; git status --short | head
```

```
- claim: table3-similarity-scores
    agrees: true
    outcome: partially_reproduced
    reason: STRF 0.200 is in tolerance. Color 0.079 is just outside 0.07 ± 0.007. SF/phase/ori 0.282 is
      far from 0.17 [26].
    response: No change.
  - claim: hue-luminance-only-combined
    agrees: true
    outcome: blocked
    reason: Hue and luminance similarities are not deposited separately.
    response: No change.
  - claim: od-block-glm
    agrees: true
    outcome: blocked
    reason: No OD-block spikes.
    response: No change.
findings:
- kind: data_missing
  severity: major
  notebook: reproduce_chu_2014.ipynb
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/chu-2014/reproduce_chu_2014.ipynb'))
out=open('/tmp/claude/nb.txt','w') if __import__('os').path.isdir('/tmp/claude') else None
import os
p=os.environ.get('TMPDIR','/tmp/claude'); out=open(p+'/nb.txt','w'); print(p)
for i,c in enumerate(nb['cells']):
    out.write(f"\n##### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}\n"+''.join(c['source'])+'\n')
    for o in c.get('outputs',[]):
        if 'text' in o: out.write('--- OUT\n'+''.join(o['text'])+'\n')
        elif 'data' in o: out.write('--- OUT\n'+''.join(o['data'].get('text/plain',''))+'\n')
print(len(nb['cells']))
E
grep -n '^- claim\|^verifications\|^findings\|^- round\|^  - claim' attempts/chu-2014-01.yaml | awk -F: '{printf "%s:%s ",$1,$3$2}' | head -c 9000
wc $TMPDIR/nb.txt; cat executed/chu-2014/result.json executed/chu-2014/.clean-run.json; cat entries/chu-2014/pvc5.py
```

```
/tmp/claude-1001
161
24: sample-units-pairs- claim 41: double-detections- claim 48: figs1-temporal-cutoff- claim 53: fig1de-od-depth- claim 74: fig1f-od-similarity-skew- claim 86: fig2g-3g-4h-unimodal-similarities- claim 101: strf-sta-stc-counts- claim 106: color-tuned-cells- claim 111: fig4fg-hue-luminance-preference- claim 116: fig5-similarity-declines-with-distance- claim 129: firing-rates- claim 146: figs2-evoked-vs-spontaneous- claim 151: fig7-significant-fraction- claim 173: fig7-height-vs-significance- claim 179: fig6hi-raw-peak-declines- claim 205: fig6jk-cp-declines- claim 222: fig6lm-cs-weak-decline- claim 250: fig8-od-pair-types- claim 272: fig8-layer4-od- claim 292: fig8-color-pairs- claim 297: fig8-depth- claim 318: fig9ac-cp-explained-variance- claim 336: cp-goodness-of-fit- claim 352: fig9bd-auc-above-chance- claim 368: fig9bd-auc-above-shuffled- claim 389: cs-explained-variance- claim 411: cs-shuffled-near-chance- claim 433: pair-cv-slightly-better- claim 445: table1-od-non-significant- claim 468: od-third-monkey- claim 472: table1-cp-single-factor-variance- claim 499: table1-cs-single-factor-variance- claim 526: table1-best-predictors- claim 544: color-strongest-predictor- claim 561: strf-sta-beats-energy- claim 566: orientation-sf-alone- claim 572: table1-single-factor-betas- claim 600: table1-combined-betas- claim 629: cv-distance-single-factor- claim 650: fig11ef-distance-adds-nothing- claim 678: fig11ef-tunings-add- claim 698: fig11ad-order-of-factors- claim 717: distance-equal-sampling- claim 738: vertical-diagonal-distance- claim 759: fig10ab-factor-correlations- claim 772: fig10cd-reduced-additivity- claim 789: model-selection-three-factors- claim 809: table2-likelihood-ratio- claim 830: table3-reduced-model-variance- claim 850: table3-reduced-betas- claim 880: table3-consistent-across-monkeys- claim 886: table3-similarity-scores- claim 904: hue-luminance-only-combined- claim 910: od-block-glm- claim 915:verifications 925: sample-units-pairs 
[... 365 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/chu-2014-01.yaml",
 "offset": 60,
 "limit": 470
}
```

```
60	    offset. The sign of the overall median follows from the assumed sign and is not an independent test;
61	    the depth is. With the opposite sign the overall median is +0.18 and the lowest median is at 0.6 mm.
62	    The depth rests on 8 units: in bootstraps over units 1.2 mm has the lowest median in 63% and 1.6 mm
63	    in 24%. The index spans 0.95 to 1.73 at each depth. The medians by depth that Figure 1D draws for
64	    M1, read by eye, agree with the assumed sign (r = +0.86 over the seven depths) and not with the opposite
65	    one.'
66	  deviations:
67	  - Tested on M1 only. M2 is not in the data set, and the M1 part of the criterion decides.
68	  - The OD index of each unit is recovered from the pairwise OD similarities, which are 1 - |a - b| (2.4.4).
69	    The recovery fits all 2278 pairs exactly and leaves the sign and an offset open.
70	  - 'Assumed: the sign of the OD index, which the files do not give, is the one that makes most units
71	    contralateral (Results 3.4, "the higher number of contralateral OD cells sampled"; 3.1.1). The offset
72	    is known within 0.23, and the middle and both ends are run.'
73	  - No unit of M1 in the pair files lies at 0.2 mm, the depth the criterion leaves out.
74	- claim: fig1f-od-similarity-skew
75	  outcome: reproduced
76	  notebook: reproduce_chu_2014.ipynb
77	  output: claim:fig1f-od-similarity-skew
78	  notes: OD similarity has skewness -0.80, its mode is in the top bin (567 of 2278 pairs from 0.8 to 1),
79	    and it runs from -0.77 to 1, with 10.1% of pairs below 0. The three pair sets agree. With bins of
[... 450 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/chu-2014-01.yaml",
 "offset": 530,
 "limit": 420
}
```

```
530	  seed_sensitive: true
531	  notes: STRF ranks first and color second for CP, and color ranks first for CS, as in the paper. Second
532	    for CS is STRF (-12.7%) and not SF/phase/orientation (-14.0%). The two are nearly tied, and one of
533	    the five seeds puts SF/phase/orientation second, which gives the paper's whole order. The fit to all
534	    pairs without cross-validation also gives the paper's order. All values for CS are negative. The other
535	    pair sets agree with the outcome. With recomputed strengths STRF ranks first for CS, and the outcome
536	    would be not reproduced. Without strengths under 0.0005 the paper's whole order holds.
537	  deviations:
538	  - Tested on M1 only. M2 is not in the data set, and the M1 part of the criterion decides.
539	  - The pair set is open (O1). It is run on all 2278 pairs, on the 2257 without same-channel pairs, and
540	    on the 2196 the file keeps with Tag = 1. That Tag stands for the paper's exclusions is an assumption,
541	    as it is not documented.
542	  - The four significant pairs with a deposited strength of 0 are left out of the strength models, as
543	    their log does not exist.
544	- claim: color-strongest-predictor
545	  outcome: reproduced
546	  notebook: reproduce_chu_2014.ipynb
547	  output: claim:color-strongest-predictor
548	  notes: By single-factor explained variance averaged over CP and CS, reading (b), color ranks first (-3.2%)
549	    and STRF second (-5.9%). This holds for five seeds and all pair sets, though the averages are negative.
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; show(){ awk -v a="##### [$1]" -v b="##### [$(( $2+1 ))]" 'index($0,a)==1{p=1} index($0,b)==1{p=0} p' nb.txt; }; show 0 5 | cut -c1-900
```

```
##### [0] markdown id=c000 tags=None
# Tuning similarity, distance and spontaneous spike correlation in macaque V1 (Chu et al. 2014)

Paper. Chu, Chien and Hung (2014), "Tuning dissimilarity explains short distance decline of spontaneous spike correlation in macaque V1", Vision Research 96, 113-132, [doi:10.1016/j.visres.2014.01.008](https://doi.org/10.1016/j.visres.2014.01.008).

Data set. [CRCNS pvc-5](https://crcns.org/data-sets/vc/pvc-5), doi:10.6080/K0J1012K, version `unversioned`. CRCNS does not version its data sets, so there is one published version to choose. The MD5 sum of the file read is that of `crcns-pvc5.zip` in the data set's `checksums.md5`, printed below. The zip is opened in place over range requests.

Claims. `claims/chu-2014.yaml`, written from the publisher's article in press proof (4 February 2014) of the paper. The supplement (Figures S1 to S3) was not available.

What can be tested. The paper has two monkeys, M1 and M2, and a third for one control. The data set holds M1 only: pairwise tuning similarities, distances and correlogram measures of 2278 pairs, and the spikes of the spontaneous block. 40 claims are tested in M1 and 14 are blocked.

| Claim | Tested |
|---|---|
| `sample-units-pairs` | yes, in M1 |
| `double-detections` | blocked, data missing |
| `figs1-temporal-cutoff` | blocked, data missing |
| `fig1de-od-depth` | yes, in M1 |
| `fig1f-od-similarity-skew` | yes, in M1 |
| `fig2g-3g-4h-unimodal-similarities` | yes, in M1 |
| `strf-sta-stc-counts` | blocked, data missing |
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; show(){ awk -v a="##### [$1]" -v b="##### [$(( $2+1 ))]" 'index($0,a)==1{p=1} index($0,b)==1{p=0} p' nb.txt; }; show 18 20; show 50 65
```

```
##### [18] code id=rev1-03 tags=['finding-small-strengths']
y_, sig_ = Y[at], Z[at]
print("pairs marked significant:", int(Z.sum()), "; corrected height 0:", int((Z & (Y == 0)).sum()), ", under 0.0002:", int((Z & (Y < 2e-4)).sum()), ", under 0.0005:", int((Z & (Y < 5e-4)).sum()), "; median height of the pairs marked not significant:", round(float(np.median(Y[~Z])), 5))
for name, k in (("significant, under 0.0002", sig_ & (y_ < 2e-4)), ("significant, 0.0002 to 0.0005", sig_ & (y_ >= 2e-4) & (y_ < 5e-4)), ("significant, 0.0005 and over", sig_ & (y_ >= 5e-4)), ("not significant", ~sig_)):
    print(f"  {name:30s} {k.sum():4d} pairs with spikes; significant when recomputed, four jitter readings: {[int(g[k].sum()) for g, _, _ in JITTER.values()]}; median raw height in the file {np.median(raw[at][k]):.4f}")
s_ = Z & (Y > 0)
print("log10 strength of the significant pairs, bins of 0.25 from -4.25 to -2:", np.histogram(np.log10(Y[s_]), np.arange(-4.25, -1.9, .25))[0])
for t in (0, 1e-4, 2e-4, 5e-4):
    v = np.log(Y[Z & (Y > t)]); print(f"  strengths over {t:g}: {len(v)} pairs, skewness of the log {stats.skew(v):+.2f}, Kolmogorov-Smirnov test of a normal log p {stats.kstest((v - v.mean()) / v.std(), 'norm')[1]:.2g}")
--- OUT
pairs marked significant: 441 ; corrected height 0: 4 , under 0.0002: 14 , under 0.0005: 31 ; median height of the pairs marked not significant: 0.00076
  significant, under 0.0002        14 pairs with spikes; significant when recomputed, four jitter readings: [2, 1, 2, 2]; median raw height in the file 0.0026
  significant, 0.0002 to 0.0005    17 pairs with spikes; significant when recomputed, four jitter readings: [0, 0, 0, 0]; median raw height in the file 0.0039
  significant, 0.0005 and over    397 pairs with spikes; significant when recomputed, four jitter readings: [269, 269, 245, 262]; median raw height in the file 0.0214
  not significant                1783 pairs with spikes; significant when recomputed, four jitter readings: [239, 221, 216, 22
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; show(){ awk -v a="##### [$1]" -v b="##### [$(( $2+1 ))]" 'index($0,a)==1{p=1} index($0,b)==1{p=0} p' nb.txt; }; show 94 109; show 119 125
```

```
##### [94] code id=c091 tags=None
def singles(claim, s="a", offset=0, n=200):
    """The five single-factor models on the same splits."""
    rng = rng_for(claim, offset); splits = [SETS[s].split(rng) for _ in range(n)]
    return [cross_validate(SETS[s], [k], None, n, splits=splits) for k in range(5)]
def full_p(s, cols, m):
    D_ = SETS[s]; return (logit(D_.X[:, cols], D_.Z)[1] if m == "cp" else linear(D_.X[D_.s][:, cols], np.log(D_.Y[D_.s]))[1])[1:]
def pr(r, m, k=0): return "/".join(f"{v:.2g}" for v in p_readings(r, m, k).values())

##### [95] markdown id=c092 tags=None
## OD alone (Table 1)

Claim `table1-od-non-significant`. OD similarity is the least predictive factor and is not significant for either correlation probability or correlation strength in either monkey.

The paper's test. 3.5.4 says that OD "was already non-significant as a single factor upon cross-validation", so the p-values with cross-validation (O4) are judged. Its other statement, p > 0.2 at the screening of the single-factor models, does not mention cross-validation, and the fit to all pairs is shown beside.

##### [96] code id=c093 tags=['claim:table1-od-non-significant']
for s in SETS:
    r = singles("table1-od-non-significant", s)
    for m in ("cp", "cs"):
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; show(){ awk -v a="##### [$1]" -v b="##### [$(( $2+1 ))]" 'index($0,a)==1{p=1} index($0,b)==1{p=0} p' nb.txt; }; show 134 142
```

```
##### [134] markdown id=c131 tags=None
## Equal numbers of pairs per distance

Claim `distance-equal-sampling`. With the same number of pairs at each distance, distance and OD similarity remain weak and non-significant for correlation probability and correlation strength, so uneven sampling does not explain their weakness.

##### [135] code id=c132 tags=['claim:distance-equal-sampling']
def sampled(s, m, rng, size=64):
    D_ = SETS[s]; h = np.rint(D_.X[:, 4] / .2).astype(int); return D_.keep(np.sort(np.concatenate([rng.choice(v, min(size, len(v)), replace=False) for v in (np.where(h == q)[0] for q in range(8))])))
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        rng, runs = rng_for("distance-equal-sampling", o), {"one factor": [], "five factors": []}
        for _ in range(20):                      # 20 subsamples, 10 cell splits of each; the paper gives no number
            q = sampled(s, None, rng); splits = [q.split(rng) for _ in range(10)]
            runs["five factors"].append(cross_validate(q, ALL, None, 10, splits=splits)); one = [cross_validate(q, [k], None, 10, splits=splits) for k in (0, 4)]
            runs["one factor"].append({k: np.c_[one[0][k], one[1][k]] for k in ("b_cp", "b_cs", "p_cp", "p_cs")} | {k: np.c_[one[0][k], one[1][k]] for k in ("cp", "cs")})
        for name, r in runs.items():
            col = (0, 1) if name == "one factor" else (0, 4); line = []
            for k, f in zip(col, ("OD", "distance")):
                for m in ("cp", "cs"):
                    b, p = np.concatenate([x["b_" + m][:, k] for x in r]), np.concatenate([x["p_" + m][:, k] for x in r]); c = f"/{z_p(np.concatenate([x[m][:, k] for x in r])):.2g}" if name == "one factor" else ""; line.append(f"{f} {m.upper()} {np.median(b):+.2f} p {np.median(p):.2g}/{z_p(b):.2g}{c}")
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; show(){ awk -v a="##### [$1]" -v b="##### [$(( $2+1 ))]" 'index($0,a)==1{p=1} index($0,b)==1{p=0} p' nb.txt; }; show 150 155
```

```
##### [150] code id=c147 tags=['claim:table3-reduced-betas']
paper, tol = np.array([.79, 3.18, 2.96, .48, .28, .73]), np.array([.079, .318, .296, .048, .028, .073])
print("order: SF/phase/ori, STRF, color; paper, M1:", paper)
for s in SETS: beta_table("table3-reduced-betas", s, [1, 2, 3], paper, tol)
for s in SETS:
    for n in (20, 200):
        for o in SEEDS if s == "a" else (0,):
            rng = rng_for("table3-reduced-betas", o); a, b = cross_validate(SETS[s], [1, 2, 3], rng, n), cross_validate(SETS[s], ALL, rng, n)
            print(f"set ({s}) {n:3d} fits, seed +{o}: three against five factors, t-test p, CP {stats.ttest_ind(a['b_cp'], b['b_cp'][:, 1:4])[1]}, CS {stats.ttest_ind(a['b_cs'], b['b_cs'][:, 1:4])[1]}")
--- OUT
order: SF/phase/ori, STRF, color; paper, M1: [0.79 3.18 2.96 0.48 0.28 0.73]

--- OUT
set (a) a, training fits CP [0.928 2.474 1.935]  CS [0.51  0.345 0.739]  within tolerance 2 of 6; sign as printed 6 of 6
set (a) b, all pairs     CP [0.889 2.454 1.981]  CS [0.477 0.326 0.744]  within tolerance 2 of 6; sign as printed 6 of 6

--- OUT
set (b) a, training fits CP [0.952 2.415 1.94 ]  CS [0.504 0.332 0.754]  within tolerance 2 of 6; sign as printed 6 of 6
set (b) b, all pairs     CP [0.899 2.405 1.983]  CS [0.462 0.317 0.751]  within tolerance 2 of 6; sign as printed 6 of 6

[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; show(){ awk -v a="##### [$1]" -v b="##### [$(( $2+1 ))]" 'index($0,a)==1{p=1} index($0,b)==1{p=0} p' nb.txt; }; show 156 161
```

```
##### [156] code id=rev1-08 tags=['check-redraws']
def redraw(s, repeats=100, n=20):
    """The paper's test (20 splits against 20 others) redrawn: change in EV and p for each factor left out, CP and CS."""
    rng, out = rng_for("fig11ef-tunings-add", 1), []
    for _ in range(repeats):
        sp = [[SETS[s].split(rng) for _ in range(n)] for _ in range(2)]; five = cross_validate(SETS[s], ALL, None, n, splits=sp[0])
        four = [cross_validate(SETS[s], [c for c in ALL if c != k], None, n, splits=sp[1]) for k in ALL]
        out.append([[(five[m].mean() - f[m].mean(), stats.ttest_ind(five[m], f[m])[1]) for m in ("cp", "cs")] for f in four])
    return np.array(out)
for s in ["a"] + list(OTHER):
    q = redraw(s); up = (q[..., 0] > 0) & (q[..., 1] < .05); down = (q[..., 0] < 0) & (q[..., 1] < .05)
    print(f"{s:32s} draws of 100 by number of the 6 tuning comparisons that are significant (0 to 6): {np.bincount(up[:, 1:4].sum((1, 2)), minlength=7)}; distance adds significantly for CP in {up[:, 4, 0].sum()}, CS in {up[:, 4, 1].sum()}, lowers EV in {down[:, 4, 0].sum()} and {down[:, 4, 1].sum()}; mean change by distance {q[:, 4, 0, 0].mean():+.2f} and {q[:, 4, 1, 0].mean():+.2f} points")
--- OUT
a                                draws of 100 by number of the 6 tuning comparisons that are significant (0 to 6): [21 18 50 10  1  0  0]; distance adds significantly for CP in 1, CS in 1, lowers EV in 4 and 4; mean change by distance -0.64 and -2.76 points

--- OUT
file, CS over 0.0002             draws of 100 by number of the 6 tuning comparisons that are significant (0 to 6): [18 19 47 13  2  1  0]; distance adds significantly for CP in 1, CS in 2, lowers EV in 4 and 2; mean change by distance -0.64 and -1.97 points

--- OUT
file, CS over 0.0005             draws of 100 by number of the 6 tuning comparisons that are significant (0 to 6): [18 17 35 18 11  1  0]; distance adds significantly for CP in 1, CS in 4, lowers EV in 4 and 0; mean change by distance -0.64 and +0.29 p
[... 170 more lines not kept]
```

**Agent**

The review agrees with all 54 outcomes, so this round is wording fixes, a few missing markings and extra outputs. I'm checking the relevant criteria before I edit.

**Agent calls Bash**

```bash
sed -n 1,75p claims/chu-2014.yaml; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/chu-2014.yaml'))
for x in c['claims']:
    if x['id'] in ('firing-rates','color-strongest-predictor','model-selection-three-factors','fig6lm-cs-weak-decline','fig6hi-raw-peak-declines','vertical-diagonal-distance','table3-reduced-model-variance','fig11ef-distance-adds-nothing','fig8-od-pair-types','table1-cp-single-factor-variance','distance-equal-sampling','fig9bd-auc-above-shuffled','pair-cv-slightly-better','fig11ad-order-of-factors','table3-reduced-betas'):
        print('\n##',x['id']);print(x.get('statement'));print(x.get('expected'));print(x.get('criterion'))
E
```

```
# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
# header calls it the version of record; its pages are the publisher's "article in press" proof
# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
# so. The first reader could not render the PDF and saw no figure. The check of 2026-12-22 rendered it
# (PyMuPDF) and read Figures 1 to 11; values read off a figure are approximate and are said to be so.
# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
# is meant to hold; no claim or criterion comes from it.
# Code: the paper links none. It names only the deposit at http://crcns.org/.
# p-values printed as powers of ten (10^-5, 10^-10, 10^-18, 10^-30, and 1.4*e-07 in Figure 6I) have
# a garbled or unusual form in the text, so the checker reports them; they were confirmed by reading.
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def check\|proposed\|seed_sensitive\|assumed\|agrees" tools/entry.py | head -40; grep -n "0.0002\|10^\|axis\|Fig. 6L\|Figure 6" paper/*008.txt | head -20; which pdftoppm; curl -sI https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/crcns-pvc5.zip | grep -i "length\|etag"; nproc; date -u; ls entries/*/ -d | wc -l; git log --oneline | head -3
sed -n '/addtest\|OTHER\b/p' /dev/null; python3 -c "
import re,os
t=open(os.environ['TMPDIR']+'/nb.txt').read()
for n in (68,71,74,76,79,82,85,88,91,93,126,129,132,133,145,148):
    m=re.search(r'##### \[%d\].*?(?=\n##### \[%d\])'%(n,n+1),t,re.S); print(m.group(0)[:3500]);print()
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 405,470p tools/entry.py; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
if s:
    v=s['properties']['verifications']; print(json.dumps(v,indent=1)[:5000])
E
ls schemas; sed -n 2425,2440p paper/*008.txt; sed -n 2515,2527p paper/*008.txt; grep -n "Could not check" -A40 transcripts/chu-2014/verifier-1-report.md
grep -n "def cv\|def shuffled_runs\|def in_sample\|def beta_table\|def ms\|^trains\|at = \|ii, jj\|^diff\|^JITTER\|def tree" -A9 $TMPDIR/nb.txt | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/chu-2014/reproduce_chu_2014.ipynb')); ex=json.load(open('executed/chu-2014/reproduce_chu_2014.ipynb'))
print(len(nb['cells']), len(ex['cells']), [c['source']==d['source'] for c,d in zip(nb['cells'],ex['cells'])].count(False)); print(type(nb['cells'][0]['source']), nb['cells'][1].get('id'), nb['nbformat_minor'])
# timings per cell
for i,c in enumerate(ex['cells']):
    m=c['metadata'].get('execution')
    if m: print(i,m)
print(open('entries/chu-2014/reproduce_chu_2014.ipynb').read(300))
E
ls executed/chu-2014/.venv/bin | head -30; python tools/entry.py --help | head -30
```

```
161 161 0
<class 'list'> c001 5
1 {'iopub.execute_input': '2026-12-22T08:09:34.251918Z', 'iopub.status.busy': '2026-12-22T08:09:34.251793Z', 'iopub.status.idle': '2026-12-22T08:09:48.455562Z', 'shell.execute_reply': '2026-12-22T08:09:48.454988Z'}
3 {'iopub.execute_input': '2026-12-22T08:09:48.457593Z', 'iopub.status.busy': '2026-12-22T08:09:48.457336Z', 'iopub.status.idle': '2026-12-22T08:09:49.598388Z', 'shell.execute_reply': '2026-12-22T08:09:49.597845Z'}
5 {'iopub.execute_input': '2026-12-22T08:09:49.599748Z', 'iopub.status.busy': '2026-12-22T08:09:49.599614Z', 'iopub.status.idle': '2026-12-22T08:09:49.604811Z', 'shell.execute_reply': '2026-12-22T08:09:49.604236Z'}
8 {'iopub.execute_input': '2026-12-22T08:09:49.605796Z', 'iopub.status.busy': '2026-12-22T08:09:49.605686Z', 'iopub.status.idle': '2026-12-22T08:09:49.913623Z', 'shell.execute_reply': '2026-12-22T08:09:49.913076Z'}
9 {'iopub.execute_input': '2026-12-22T08:09:49.914769Z', 'iopub.status.busy': '2026-12-22T08:09:49.914649Z', 'iopub.status.idle': '2026-12-22T08:09:50.513632Z', 'shell.execute_reply': '2026-12-22T08:09:50.513041Z'}
10 {'iopub.execute_input': '2026-12-22T08:09:50.514832Z', 'iopub.status.busy': '2026-12-22T08:09:50.514713Z', 'iopub.status.idle': '2026-12-22T08:09:50.519631Z', 'shell.execute_reply': '2026-12-22T08:09:50.519140Z'}
11 {'iopub.execute_input': '2026-12-22T08:09:50.520593Z', 'iopub.status.busy': '2026-12-22T08:09:50.520471Z', 'iopub.status.idle': '2026-12-22T08:09:50.919629Z', 'shell.execute_reply': '2026-12-22T08:09:50.919162Z'}
12 {'iopub.execute_input': '2026-12-22T08:09:50.920591Z', 'iopub.status.busy': '2026-12-22T08:09:50.920473Z', 'iopub.status.idle': '2026-12-22T08:09:50.929144Z', 'shell.execute_reply': '2026-12-22T08:09:50.928734Z'}
13 {'iopub.execute_input': '2026-12-22T08:09:50.930149Z', 'iopub.status.busy': '2026-12-22T08:09:50.930056Z', 'iopub.status.idle': '2026-12-22T08:09:50.932970Z', 'shell.execute_reply': '2026-12-22T08:09:50.932487Z'}
14 {'iopub.execute_input': '2
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/edit1.py <<'E'
import json
P='entries/chu-2014/reproduce_chu_2014.ipynb'
nb=json.load(open(P)); C=nb['cells']; by={c['id']:c for c in C}
def lines(s): return s.splitlines(keepends=True)
def rep(id,a,b):
    s=''.join(by[id]['source']); assert s.count(a)==1,(id,a[:60],s.count(a)); by[id]['source']=lines(s.replace(a,b))
rep('c001','z = pvc5.open_zip()\n','print("MD5 of the zip as read here:", pvc5.md5_of_zip())\nz = pvc5.open_zip()\n')
rep('c096','''print("other seeds, set (a), mean EV and p reading a:")
for o in SEEDS[1:]: r = singles("table1-cp-single-factor-variance", offset=o); print("   ", [''','''print("other seeds, mean EV and p reading a:")
for s, o in itertools.product(SETS, SEEDS[1:]): r = singles("table1-cp-single-factor-variance", s, o); print(f"   set ({s}) seed +{o}: SF/phase/ori minus distance {r[1]['cp'].mean() - r[4]['cp'].mean():+.2f};", [''')
rep('c135','''D_ = Pairs(np.c_[X[:, :4], d["V_distance"]], Z, Y, i, j); print("other seeds, set (a), vertical alone, CP, reading a:", [float(f"{p_readings(cross_validate(D_, [4], rng_for('vertical-diagonal-distance', o)), 'cp')['a']:.2g}") for o in SEEDS[1:]])
''','''print("the four other seeds, set (a), p readings a/b:")
for (name, v), (model, cols) in itertools.product((("vertical", d["V_distance"]), ("diagonal", d["EU_distance"])), (("one factor", [4]), ("five factors", ALL))):
    D_ = Pairs(np.c_[X[:, :4], v], Z, Y, i, j); r = [cross_validate(D_, cols, rng_for("vertical-diagonal-distance", o)) for o in SEEDS[1:]]; k = len(cols) - 1
    print(f"   {name} {model:12s} " + "; ".join(f"{m.upper()} " + ", ".join("/".join(f"{p_readings(x, m, k)[q]:.2g}" for q in "ab") for x in r) for m in ("cp", "cs")))
''')
rep('c138','''for SEED in SEEDS[1:]: print("reading a, seed", SEED, [select("a", m, median_p)[2] for m in ("cp", "cs")])''',
'''for name, fn in (("a", median_p), ("b", ztest_p)):
    for SEED in SEEDS[1:]: print(f"reading {name}, seed", SEED, [select("a", m, fn)[2] for m in ("cp", "cs")])''')
new=[{"cell_type":"markdown","id":"rev2-01","metadata":{},"source":lines("The other model claims on the same variants. The strength cut-offs change the strength model only.")},
{"cell_type":"code","execution_count":None,"id":"rev2-02","metadata":{"tags":["check-other-strengths-rest"]},"outputs":[],"source":lines('''for s in OTHER:
    print("==", s); D_, new = SETS[s], s.startswith("recomputed")
    if new:                                          # significance is the file's own in the other two
        for o in SEEDS:
            line = []
            for name, position in (("within penetration", shank), ("within row", row)):
                q, _, D67 = shuffled_runs("fig9bd-auc-above-shuffled", s, position, o); a = cv("fig9bd-auc-above-shuffled", data=D67, offset=o, n=20)["auc"]; line.append(f"{name} {q['auc'].mean():.3f} (p {stats.ttest_ind(a, q['auc'])[1]:.1g})")
            c, q = (cv("pair-cv-slightly-better", s, offset=o, kind=k)["auc"].mean() for k in ("cell", "pair"))
            print(f" seed +{o}: AUC model {a.mean():.3f}, shuffled " + ", ".join(line) + f" | AUC cells {c:.3f}, pairs {q:.3f}, {100 * (q / c - 1):+.1f}%")
    for o in SEEDS:
        t, big, line = tree(s, o), tree(s, o, 200), []
        for m in ("cp", "cs") if new else ("cs",):
            up = [big[tuple(sorted(c + (2,)))][m].mean() - big[c][m].mean() for c in big if 2 not in c]
            g = [(t[tuple(sorted(c + (4,)))][m].mean() - t[c][m].mean(), stats.ttest_ind(t[tuple(sorted(c + (4,)))][m], t[c][m])[1]) for c in t if 4 not in c and len(c) >= 3]
            line.append(f"{m.upper()} STRF raises EV in {sum(x > 0 for x in up)} of {len(up)}, distance at p < 0.05 in {sum(x > 0 and p < .05 for x, p in g)} of {len(g)} (three or more factors)")
        rng, runs = rng_for("distance-equal-sampling", o), {1: [], 5: []}
        for _ in range(20):
            q = sampled(s, None, rng); splits = [q.split(rng) for _ in range(10)]
            runs[5].append(cross_validate(q, ALL, None, 10, splits=splits)); one = [cross_validate(q, [k], None, 10, splits=splits) for k in (0, 4)]
            runs[1].append({k: np.c_[one[0][k], one[1][k]] for k in ("b_cp", "b_cs", "p_cp", "p_cs")})
        eq = []
        for n_f, r in runs.items():
            for k, f in zip((0, 1) if n_f == 1 else (0, 4), ("OD", "distance")):
                for m in ("cp", "cs") if new else ("cs",): eq.append(f"{f} {m.upper()} ({n_f}) {np.median(np.concatenate([x['p_' + m][:, k] for x in r])):.2g}/{z_p(np.concatenate([x['b_' + m][:, k] for x in r])):.2g}")
        three, five = (lambda rng: (cross_validate(D_, [1, 2, 3], rng, 20), cross_validate(D_, ALL, rng, 20)))(rng_for("table3-reduced-betas", o))
        print(f" seed +{o}: order of factors: " + "; ".join(line) + "\\n      equal sampling, p readings a/b (factors in the model): " + "; ".join(eq)
              + "\\n      three against five factors, 20 fits, p: CP", stats.ttest_ind(three["b_cp"], five["b_cp"][:, 1:4])[1] if new else "as with the file", "CS", stats.ttest_ind(three["b_cs"], five["b_cs"][:, 1:4])[1])
    b3 = cv("table3-reduced-betas", s, [1, 2, 3]); b3 = np.r_[b3["b_cp"].mean(0), b3["b_cs"].mean(0)]; w = np.array([.79, 3.18, 2.96, .48, .28, .73]), np.array([.079, .318, .296, .048, .028, .073])
    print("  coefficients of the three-factor model", b3, "within tolerance", int((abs(b3 - w[0]) <= w[1]).sum()), "of 6")
    for name, v in (("vertical", d["V_distance"]), ("diagonal", d["EU_distance"])):
        Q = Pairs(np.c_[D_.X[:, :4], v[at] if new else v], D_.Z, D_.Y, D_.i, D_.j, D_.n); line = []
        for model, cols in (("one factor", [4]), ("five factors", ALL)):
            r = cross_validate(Q, cols, rng_for("vertical-diagonal-distance")); k = len(cols) - 1
            line.append(f"{model} CP p {'/'.join(pr(r, 'cp', k).split('/')[:2])}, all pairs {logit(Q.X[:, cols], Q.Z)[1][-1]:.2g}, CS p {'/'.join(pr(r, 'cs', k).split('/')[:2])}, all pairs {linear(Q.X[Q.s][:, cols], np.log(Q.Y[Q.s]))[1][-1]:.2g}")
        print(f"  {name}, readings a/b and the fit to all pairs: " + "; ".join(line))''')}]
k=[n for n,c in enumerate(C) if c['id']=='rev1-09'][0]; C[k:k]=new
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
p='entries/chu-2014/pvc5.py'; s=open(p).read()
s=s.replace('import io\nimport zipfile\nimport zlib\n','import hashlib\nimport io\nimport urllib.request\nimport zipfile\nimport zlib\n')
s=s.replace('''def load_pairs(z):''','''def md5_of_zip():
    """MD5 of the whole archive, streamed and not kept, to compare with the published checksums.md5."""
    h = hashlib.md5()
    with urllib.request.urlopen(URL) as r:
        while block := r.read(2**20):
            h.update(block)
    return h.hexdigest()


def load_pairs(z):''',1)
open(p,'w').write(s)
E
tail -c 30 entries/chu-2014/reproduce_chu_2014.ipynb | xxd | tail -2
cp entries/chu-2014/reproduce_chu_2014.ipynb $TMPDIR/w/orig.ipynb
python3 $TMPDIR/w/edit1.py && git diff --stat -- entries
cat > $TMPDIR/w/smoke.py <<'E'
import json,sys,time,os,itertools
sys.path.insert(0,'entries/chu-2014')
import matplotlib; matplotlib.use('Agg')
import pvc5
o=pvc5.jitter_test
pvc5.jitter_test=lambda *a,**k:o(*a,n_jit=60)
nb=json.load(open('entries/chu-2014/reproduce_chu_2014.ipynb'))
G={}
skip={'c102','c105','c123','c129','c132','c132','rev1-06','rev1-08','c147'}
for c in nb['cells']:
    if c['cell_type']!='code': continue
    s=''.join(c['source'])
    if c['id']=='c126': s=s.split('for s in SETS:')[0]
    if c['id'] in skip-{'c132','c123'}: continue
    t=time.time(); 
    quiet=c['id'] not in ('c001','c096','c135','c138','rev2-02')
    import io,contextlib
    b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): exec(compile(s,c['id'],'exec'),G)
    except Exception as e: print(c['id'],'FAILED'); print(b.getvalue()[-500:]); raise
    print(c['id'],round(time.time()-t,1)); 
    if not quiet: print(b.getvalue()[-9000:])
    if c['id']=='rev2-02': break
E
MPLCONFIGDIR=$TMPDIR executed/chu-2014/.venv/bin/python $TMPDIR/w/smoke.py; date -u
```

```
00000000: 7422 3a20 342c 0a20 226e 6266 6f72 6d61  t": 4,. "nbforma
00000010: 745f 6d69 6e6f 7222 3a20 350a 7d0a       t_minor": 5.}.
 entries/chu-2014/pvc5.py                  | 11 +++++
 entries/chu-2014/reproduce_chu_2014.ipynb | 69 +++++++++++++++++++++++++++++--
 2 files changed, 76 insertions(+), 4 deletions(-)
c001 14.0
data set pvc-5 version unversioned
febcda4aadfbb1b29532420f6d8055b6  crcns-pvc5-data-description.pdf
fa35a98fd8fb92165e1c5efe6b22809c  crcns-pvc5.zip
3761394bb30a5525f09596158df2dd9c  filelist.txt

MD5 of the zip as read here: fa35a98fd8fb92165e1c5efe6b22809c

c003 0.9
rev1-02 0.0
c006 0.3
c007 0.6
c008 0.0
c009 0.4
c010 0.0
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/smoke2.py <<'E'
import json,sys,time
sys.path.insert(0,'entries/chu-2014')
import matplotlib; matplotlib.use('Agg')
import pvc5
o=pvc5.jitter_test
pvc5.jitter_test=lambda *a,**k:o(*a,n_jit=20)
pvc5.md5_of_zip=lambda:'skipped'
nb=json.load(open('entries/chu-2014/reproduce_chu_2014.ipynb'))
src={c['id']:''.join(c['source']) for c in nb['cells']}
G={}
import io,contextlib
def run(name,s):
    t=time.time()
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(s,name,'exec'),G)
    print(name,round(time.time()-t,1),flush=True)
for c in ('c001','c003','c014','c067','c080','c091','c118'): run(c,src[c])
run('tree',src['c126'].split('\nfor s in SETS')[0]); run('sampled',src['c132'].split('\nfor s in SETS')[0])
run('setup',src['rev1-05'].split('\nT1 =')[0])
G['OTHER']={k:v for k,v in G['OTHER'].items() if k in ('file, CS over 0.0005','recomputed, window, one train')}
G['SEEDS']=(0,1000)
t=time.time(); exec(compile(src['rev2-02'],'new','exec'),G); print(round(time.time()-t,1),'s for 2 sets x 2 seeds')
E
time timeout 170 env MPLCONFIGDIR=$TMPDIR executed/chu-2014/.venv/bin/python $TMPDIR/w/smoke2.py
```

```
c001 10.6
c003 0.9
c014 12.9
c067 0.0
c080 0.0
c091 0.0
c118 0.0
tree 0.0
sampled 0.0
setup 0.0
entries/chu-2014/pvc5.py:278: RuntimeWarning: invalid value encountered in scalar divide
  chi = sum((y[g].sum() - p[g].sum())**2 / (p[g].mean() * (1 - p[g].mean()) * len(g)) for g in parts)
entries/chu-2014/pvc5.py:267: RuntimeWarning: divide by zero encountered in scalar divide
  return 100 * (1 - ((y - p)**2).sum() / ((y - y.mean())**2).sum())
executed/chu-2014/.venv/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3037: RuntimeWarning: invalid value encountered in divide
  c /= stddev[:, None]
executed/chu-2014/.venv/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3038: RuntimeWarning: invalid value encountered in divide
  c /= stddev[None, :]
entries/chu-2014/pvc5.py:272: RuntimeWarning: invalid value encountered in scalar divide
  return (r[y > 0].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit2.py <<'E'
import json
P='entries/chu-2014/reproduce_chu_2014.ipynb'
nb=json.load(open(P)); by={c['id']:c for c in nb['cells']}
def rep(id,a,b):
    s=''.join(by[id]['source']); assert s.count(a)==1,(id,a[:60],s.count(a)); by[id]['source']=s.replace(a,b).splitlines(keepends=True)
rep('rev2-02','    for o in SEEDS:\n        t, big, line = tree(s, o), tree(s, o, 200), []','    for o in SEEDS if new else (0,):\n        t, big, line = tree(s, o), tree(s, o, 200) if o == 0 else None, []')
rep('rev2-02','            up = [big[tuple','            up = [] if big is None else [big[tuple')
rep('rev2-02','line.append(f"{m.upper()} STRF raises EV in {sum(x > 0 for x in up)} of {len(up)}, distance','line.append(m.upper() + (f" STRF raises EV in {sum(x > 0 for x in up)} of {len(up)}," if up else "") + f" distance raises it')
rep('rev2-01','The strength cut-offs change the strength model only.','The strength cut-offs change the strength model only, and are run at the claim\'s seed. The part of `fig11ad-order-of-factors` on STRF uses 200 splits and is run at the claim\'s seed; the tests are run at all five.')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/w/edit2.py
cat > $TMPDIR/w/jit.py <<'E'
import json,sys,pickle,os,time
sys.path.insert(0,'entries/chu-2014')
import pvc5; pvc5.md5_of_zip=lambda:'skipped'
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/chu-2014/reproduce_chu_2014.ipynb')); src={c['id']:''.join(c['source']) for c in nb['cells']}
G={}
for c in ('c001','c003','c014'): exec(compile(src[c],c,'exec'),G)
pickle.dump({k:G[k] for k in ('d','spikes','rate_in_file','JITTER','unit')},open(os.environ['TMPDIR']+'/w/jit.pkl','wb')); print('saved')
E
cat > $TMPDIR/w/new.py <<'E'
import json,sys,pickle,os,re
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'entries/chu-2014')
import matplotlib; matplotlib.use('Agg')
import pvc5
S=pickle.load(open(os.environ['TMPDIR']+'/w/jit.pkl','rb'))
pvc5.md5_of_zip=lambda:''; pvc5.open_zip=lambda:None; pvc5.load_pairs=lambda z:S['d']; pvc5.load_spikes=lambda z:(S['spikes'],S['rate_in_file']); pvc5.match_units=lambda *a:S['unit']
pvc5.jitter_test=lambda *a,**k:(_ for _ in ()).throw(StopIteration)
nb=json.load(open('entries/chu-2014/reproduce_chu_2014.ipynb')); src={c['id']:''.join(c['source']) for c in nb['cells']}
G={}; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(src['c001'],G); exec(src['c003'],G); exec(src['c014'].split('JITTER = {}')[0],G); G['JITTER']=S['JITTER']
    for c in ('c067','c080','c091','c118'): exec(src[c],G)
    exec(src['c126'].split('\nfor s in SETS')[0],G); exec(src['c132'].split('\nfor s in SETS')[0],G); exec(src['rev1-05'].split('\nT1 =')[0],G)
want=sys.argv[1].split('|'); G['OTHER']={k:v for k,v in G['OTHER'].items() if k in want}
exec(src['rev2-02'],G)
E
time MPLCONFIGDIR=$TMPDIR executed/chu-2014/.venv/bin/python $TMPDIR/w/jit.py
```

**Agent calls Bash**

```bash
pdf=paper/10.1016-j.visres.2014.01.008.pdf; python3 -c "import fitz; print(fitz.__doc__)" ; which pdftoppm mutool gs; sed -n 1950,1985p paper/*008.txt; grep -n "GLM coefficient\|p < 0.2\|p > 0.2\|2.4.9" paper/*008.txt; grep -n -A22 "2.4.9" paper/*008.txt | head -40; cat transcripts/chu-2014/verifier-1-report.md | sed -n 1,110p | cut -c1-600
```

```
data set pvc-5 version unversioned
febcda4aadfbb1b29532420f6d8055b6  crcns-pvc5-data-description.pdf
fa35a98fd8fb92165e1c5efe6b22809c  crcns-pvc5.zip
3761394bb30a5525f09596158df2dd9c  filelist.txt

MD5 of the zip as read here: skipped
files under rawSpikeTime: 46 channels; variables of the pair files:
  rawCCHpeakheight     n 2278  min   0.0000  max  0.0546  mean  0.0140  SD 0.0082  NaN 0
  CCG_peakH            n 2278  min   0.0000  max  0.0069  mean  0.0010  SD 0.0008  NaN 0
  SigPairs             n 2278  min   0.0000  max  1.0000  mean  0.1936  SD 0.3951  NaN 0
  Tag                  n 2278  min   0.0000  max  1.0000  mean  0.9640  SD 0.1863  NaN 0
  OD_simi2             n 2278  min  -0.7737  max  1.0000  mean  0.5139  SD 0.3517  NaN 0
  SF_phase_Ori_simi    n 2278  min  -0.5020  max  0.9262  mean  0.2817  SD 0.2729  NaN 0
  STRFsimi             n 2278  min  -0.6616  max  0.9332  mean  0.2002  SD 0.2503  NaN 0
  color_simi           n 2278  min  -0.6331  max  0.8622  mean  0.0795  SD 0.2051  NaN 0
  V_distance           n 2278  min   0.0000  max  1.2000  mean  0.4209  SD 0.3046  NaN 0
  H_distance           n 2278  min   0.0000  max  1.4000  mean  0.5121  SD 0.3644  NaN 0
  EU_distance          n 2278  min   0.0000  max  1.8439  mean  0.7355  SD 0.3521  NaN 0
units 68 on 47 channels; units per depth (mm): {0.4: 11, 0.6: 10, 0.8: 13, 1.0: 12, 1.2: 8, 1.4: 10, 1.6: 4}
Euclidean distance is the hypotenuse of the other two: True
[... 21 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $PWD; PY=executed/chu-2014/.venv/bin/python; export MPLCONFIGDIR=$TMPDIR; W=$TMPDIR/w
time ( $PY $W/new.py 'recomputed, window, one train|file, CS over 0.0002' >$W/o1 2>&1 & $PY $W/new.py 'recomputed, window, both|file, CS over 0.0005' >$W/o2 2>&1 & $PY $W/new.py 'recomputed, +-25 ms, one train' >$W/o3 2>&1 & $PY $W/new.py 'recomputed, +-25 ms, both' >$W/o4 2>&1 & wait ); cat $W/o1 $W/o2 $W/o3 $W/o4; sed -n 2418,2440p paper/*008.txt | tr '\n' ' '; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,difflib
s=open('attempts/chu-2014-01.yaml').read()
for w in (98,99,100,101,102,103,104,105):
    o=yaml.safe_dump(yaml.safe_load(s),sort_keys=False,width=w,allow_unicode=True); print(w,sum(1 for l in difflib.unified_diff(s.splitlines(),o.splitlines(),lineterm='',n=0) if l[:1] in '+-'))
E
python3 - <<'E'
import json
nb=json.load(open('entries/chu-2014/reproduce_chu_2014.ipynb'))
for c in nb['cells']:
    if c['id'] in ('c127','c124','c133','c148','c100','c103','c145','rev1-04','rev1-09'): print(c['id'],''.join(c['source'])[:900],'\n')
E
grep -n "firing-rates\|reads\b" attempts/chu-2014-01.yaml | head; sed -n 985,1045p attempts/chu-2014-01.yaml
```

```
98 889
99 354
100 0
101 739
102 1023
103 1360
104 1494
105 1535
c100 **Result: partially reproduced in M1, rests on an assumption.** The three tunings are each significant for strength (median training p 0.017 for SF/phase/orientation, 0.008 for STRF, 0.0006 for color). None explains variance across cells: -14.7, -14.5 and -8.1%, against 4.4, 3.2 and 8.0%. 

c103 **Result: partially reproduced in M1, changes with the seed.** STRF ranks first and color second for CP, and color ranks first for CS, as in the paper. Second for CS is STRF (-12.7%) and not SF/phase/orientation (-14.0%). 

c124 **Result: not reproduced in M1, changes with the seed.** Leaving out a tuning lowers explained variance significantly in 1 of the 6 comparisons in M1 (STRF for CP, +5.2 points, p = 0.028). Over the five seeds the count is 1, 0, 5, 2 and 1 of 6. When the test is redrawn 100 times it is 5 or more in none, and 2 most often, so the seed with 5 is an exception. 

c127 **Result: partially reproduced in M1, changes with the seed.** Adding distance to three or more factors never raises explained variance significantly (0 of 5 subsets for CP and for CS). Adding STRF raises it for all 15 subsets for CP, by at least 4.1 points, but only for 9 of 15 for CS. 

c133 **Result: reproduced in M1.** With 64 pairs per distance, OD and distance are not significant in the cross-validated fits for either measure, alone or in the five-factor model. The smallest p is 0.058, for distance alone and CP. 

c145 **Result: not reproduced in M1.** The three-factor model explains 8.7% of the variance in CP and -3.3% in CS across cells, against 12.9 and 14.2%. It does no worse than the five-factor model on the same splits (7.6 and -8.1%). 

[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'E'
import json
P='entries/chu-2014/reproduce_chu_2014.ipynb'
nb=json.load(open(P)); by={c['id']:c for c in nb['cells']}
def rep(id,*pairs):
    s=''.join(by[id]['source'])
    for a,b in pairs:
        assert s.count(a)==1,(id,a[:70],s.count(a)); s=s.replace(a,b)
    by[id]['source']=s.splitlines(keepends=True)
def add(id,t): by[id]['source']=(''.join(by[id]['source']).rstrip()+' '+t).splitlines(keepends=True)
rep('c000',("The MD5 sum of the file read is that of `crcns-pvc5.zip` in the data set's `checksums.md5`, printed below.","The MD5 sum of the zip as read here is computed below and equals the one the data set's `checksums.md5` gives for `crcns-pvc5.zip`."))
rep('rev2-02',("np.median(np.concatenate([x['p_' + m][:, k] for x in r])):.2g}","np.nanmedian(np.concatenate([x['p_' + m][:, k] for x in r])):.2g}"),
 ('        eq = []\n','''        eq, none = [], sum(int(np.isnan(x["p_cs"]).any(1).sum()) for r in runs.values() for x in r)      # as many coefficients as pairs: no p-value
        if none: eq.append(f"[{none} of 400 fits of strength have no p-value and are left out of reading a]")
'''))
add('c050',"The paper does not say over what it averaged, and the claim's criterion lists the three readings. Under the protocol a reported number that can be read in more than one way is reproduced when it matches under any of them, so no reading is assumed. The outcome still depends on it: only (b) matches, and its unit set is incomplete (90 clusters, where the paper has 107 units).")
rep('c056',('Counting an effect of the right sign and size that is significant in some of them as partial is an assumption.','The size is outside the tolerance in some of them: r = -0.049 with Tag = 1, and -0.039 for the file\'s raw peak over the 428 flagged pairs with spikes. Counting an effect that has the right sign in every variant, and is significant in some, as partial is an assumption.'))
rep('c060',('The axis of Figure 6L ends at about 0.0002 and its lowest points lie just above that.','The lowest label on the strength axis of Figure 6L and 6M is 0.0002 (it is in the paper\'s text as extracted from the figure).'))
add('c062',"One matching reading is not enough here, as it is for `firing-rates`: that rule is for a reported number that can be read in more than one way, and the criterion of this claim gives no number to match. Whether strength was log-transformed is a detail of the method that the paper leaves open. For such a detail the outcome is the one all readings give, and where they differ a choice has to be made and stated. The untransformed reading alone would give reproduced.")
add('c097',"In set (a) that order holds for all five seeds. In sets (b) and (c) the two are nearly tied and the order changes with the seed: SF/phase/orientation is above distance by at most 0.17 points at two of the five seeds in set (b) and one in set (c), and also at the seed of the next claim but one. There the rule for a partial result would be met.")
add('c106',"The criterion asks for the ranking under one of its two readings, so no reading is assumed. The outcome does depend on it: by coefficients, reading (a), STRF ranks first for CP and SF/phase/orientation second for CS.")
s=''.join(by['c121']['source']); i=s.index('This holds for the deposited correlations only.')
by['c121']['source']=(s[:i]+'''How far this depends on the strengths used ("Other strengths and significance", below):

- Deposited values without strengths under 0.0005: the paper's test still finds no contribution of distance at any of the five seeds. The likelihood ratio test finds one for CS (p = 0.031), and model selection keeps distance for CS. So the deposited values are not uniform either.
- Significance and strength recomputed from the deposited spikes: the paper's test finds none at the claim's seed (p 0.18 to 0.57 for CS), but it finds one for CS at one to three of the other four seeds. The tests on shared splits find one for CS every time, and the likelihood ratio test finds one for both measures.''').splitlines(keepends=True)
add('c127',"With recomputed correlations it is the other part that holds: STRF raises explained variance in all 15 subsets for both measures, and distance raises that of CS significantly in 2 of 5 subsets (\"Other strengths and significance\", below).")
add('c133',"This holds for the deposited values. With significance recomputed from the spikes, distance alone predicts CP in these subsamples (median training p 0.023 to 0.047 over the four readings of O6), which would make the outcome not reproduced. In the five-factor model it still does not (\"Other strengths and significance\", below).")
rep('c136',('Neither predicts strength (p 0.18 or higher).','In the five-factor model diagonal distance is at the limit for CP (p = 0.052, and 0.025 to 0.049 at the four other seeds). In the training fits neither predicts strength (p 0.18 or higher at all five seeds). The fit to all pairs, with about four times as many pairs, is less clear: p = 0.031 for diagonal distance alone, and 0.058 and 0.051 for vertical distance alone and in the five-factor model. With recomputed strengths both predict strength as well.'))
rep('c139',('**Result: partially reproduced in M1.**','**Result: partially reproduced in M1, rests on an assumption.**'))
add('c139',"With the p-values of the training fits CP also ends with the three tunings, and CS with SF/phase/orientation and color. The assumption is that the p-value is that of the coefficient in a fit, which 2.4.9 does not say. By the z-test over splits, reading (b) of O4, CP ends with STRF and color and CS with color alone, at all five seeds. No model would then end with the three tunings, and the outcome would be not reproduced. Distance is dropped under every reading.")
add('c145',"With recomputed correlations the three-factor model explains 9.9 to 12.3% of CP, and the highest of these (fixed windows, both trains) is within the tolerance of 12.9% (1.29). CS stays outside it, at 4.8 to 5.8%, so the outcome would be the same.")
s=''.join(by['rev1-09']['source'])
def r9(a,b):
    global s; assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
r9('| `table3-reduced-model-variance` | not reproduced | not reproduced | not reproduced |','| `table3-reduced-model-variance` | not reproduced | not reproduced | not reproduced; CP is within tolerance in one reading (12.3%, fixed windows, both trains), CS in none (4.8 to 5.8%) |')
r9('| `fig11ef-tunings-add` |','''| `fig9bd-auc-above-shuffled` | reproduced | the same data | reproduced, at all five seeds |
| `pair-cv-slightly-better` | reproduced | the same data | reproduced (2.1 to 3.3% higher over the seeds) |
| `fig11ad-order-of-factors` | partial, the distance part holds | partial, the distance part holds | partial, the STRF part holds and distance adds to CS in 2 of 5 subsets |
| `distance-equal-sampling` | reproduced | reproduced | not reproduced, distance alone predicts CP (p 0.023 to 0.047) |
| `vertical-diagonal-distance` | not reproduced | not reproduced | not reproduced, both distances predict CS too |
| `table3-reduced-betas` | not reproduced | not reproduced | not reproduced (0 of 6 coefficients within tolerance) |
| `fig11ef-tunings-add` |''')
r9('| reproduced | reproduced | reproduced at the claim\'s seed, fails','| reproduced | reproduced at all five seeds; the likelihood ratio test finds distance for CS (p = 0.031) | reproduced at the claim\'s seed, fails')
i=s.index(' Not repeated here:'); s=s[:i]
r9("The low explained variance across cells is not caused by the deposited values alone, since no variant reaches the paper's.","The low explained variance of the five-factor model across cells is not caused by the deposited values alone, since no variant reaches the paper's.")
r9('against 1 of 100 with the deposited values.','against 1 of 100 with the deposited values. Distance is then also significant for CP alone when distances are sampled equally, and the vertical and diagonal distances predict strength.')
by['rev1-09']['source']=s.splitlines(keepends=True)
rep('c151',('| `model-selection-three-factors` | Partially reproduced |','| `model-selection-three-factors` | Partially reproduced, rests on an assumption |'),
('and to strength by the paper\'s test in some draws.','and to strength by the paper\'s test in some draws. Without the deposited strengths under 0.0005 the paper\'s test still finds nothing at any of five seeds, but the likelihood ratio test finds distance for strength (p = 0.031) and model selection keeps it.'),
("It stays below the paper's with recomputed correlations and without the smallest strengths, though it is then positive for strength. The claims that rest on differences in that measure fail with it.","For the five-factor model it stays below the paper's in every variant. For strength it is positive with recomputed values (6.7 to 7.8%) and without strengths under 0.0005 (5.3%), and still negative without those under 0.0002 (-1.4%). Of the claims about differences in that measure, `fig11ef-tunings-add`, `fig10cd-reduced-additivity` and `cs-shuffled-near-chance` are not reproduced and `fig11ad-order-of-factors` is partial. `fig11ef-distance-adds-nothing`, a claim of no difference, is reproduced."),
('every reading is run, and an outcome that depends on the choice is marked as resting on an assumption.','every reading is run, and an outcome for which a choice between them had to be made is marked as resting on an assumption. Two more outcomes, `firing-rates` and `color-strongest-predictor`, depend on the reading and are not marked, because no choice was made: they are reproduced when one of the readings their criteria list matches, and one does.'))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

p='entries/chu-2014/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
r('| `model-selection-three-factors` | Partially reproduced |','| `model-selection-three-factors` | Partially reproduced, rests on an assumption |')
i=s.index('The outcomes use the significance'); j=s.index('Checks made on the data:')
s=s[:i]+'''The outcomes use the significance and strength the authors deposited. The notebook repeats the model claims with both
recomputed from the deposited spikes, and without the smallest strengths. Some outcomes would then differ. In particular,
with recomputed correlations horizontal distance keeps a small contribution to correlation strength beyond the tunings, so
the paper's main claim (`fig11ef-distance-adds-nothing`) is less secure than its outcome alone suggests. The deposited
values are not uniform on this either: without the strengths under 0.0005 the paper's own test still finds nothing, but the
likelihood ratio test finds distance for strength (p = 0.031), and model selection keeps it.

'''+s[j:]
r('correlogram peaks match\neach unit to a sorted cluster on its channel.','correlogram peaks match\n67 of the 68 units to a sorted cluster on their channel (the last is on channel 127, which has no spike file); the MD5 sum\nof the zip as read is the published one.')
open(p,'w').write(s)
p='questions/chu-2014.yaml'; s=open(p).read()
i=s.index('the claim is recorded as partially reproduced (the verifier'); s=s[:i].rstrip()+' the claim is recorded as partially\n    reproduced. In round 2 the verifier agreed with that outcome and reported the misreading again. Under the paper\'s\n    literal wording M1 would support the claim.\n'
open(p,'w').write(s)
E
cp entries/chu-2014/README.md $TMPDIR/w/README.bak; cp entries/chu-2014/reproduce_chu_2014.ipynb $TMPDIR/w/pre-text.ipynb
python3 $TMPDIR/w/text.py && tail -8 questions/chu-2014.yaml && python3 -c "import yaml;print(yaml.safe_load(open('questions/chu-2014.yaml'))['questions'][0]['why'])"
MPLCONFIGDIR=$TMPDIR executed/chu-2014/.venv/bin/python $TMPDIR/w/new.py 'recomputed, +-25 ms, one train' 2>&1 | grep -n "no p-value\|nan\|Warn" ; python tools/entry.py check entries/chu-2014 | tail -5; date -u
```

```
contra-contra, with slightly more contra-binoc pairs than binoc-binoc pairs (Fig. 8A). CP corrects for this
    sampling bias by normalizing for the number of pairs tested for each type of interaction. (Results 3.4)
  why: In M1 contra-contra pairs never have the most significant pairs, under any offset of the OD index, class
    limits or pair set (64 of 441 at the middle offset with thirds, 33 to 117 over the variants with all pairs),
    while contra-binocular pairs exceed binocular-binocular ones in every variant (151 and 114). As written, the
    criterion holds in one of its two parts, and the claim is recorded as partially
    reproduced. In round 2 the verifier agreed with that outcome and reported the misreading again. Under the paper's
    literal wording M1 would support the claim.
In M1 contra-contra pairs never have the most significant pairs, under any offset of the OD index, class limits or pair set (64 of 441 at the middle offset with thirds, 33 to 117 over the variants with all pairs), while contra-binocular pairs exceed binocular-binocular ones in every variant (151 and 114). As written, the criterion holds in one of its two parts, and the claim is recorded as partially reproduced. In round 2 the verifier agreed with that outcome and reported the misreading again. Under the paper's literal wording M1 would support the claim.
1:entries/chu-2014/pvc5.py:250: RuntimeWarning: divide by zero encountered in divide
13:      equal sampling, p readings a/b (factors in the model): [1 of 400 fits of strength have no p-value and are left out of reading a]; OD CP (1) 0.52/0.99; OD CS (1) 0.52/0.87; distance CP (1) 0.025/0.037; distance CS (1) 0.16/0.15; OD CP (5) 0.5/0.79; OD CS (5) 0.6/0.91; distance CP (5) 0.22/0.38; distance CS (5) 0.33/0.41
0 error(s)
Tue Dec 22 09:05:44 UTC 2026
```

**Agent**

The text is in place. One reference needs clearer wording, then the required clean run starts. I'll write the record in the same step, since the run doesn't read it.

**Agent calls Bash**

```bash
python3 - <<'E'
P='entries/chu-2014/reproduce_chu_2014.ipynb'; s=open(P).read(); a='and also at the seed of the next claim but one.'; assert s.count(a)==1
open(P,'w').write(s.replace(a,'and in both sets at the seed of `table1-best-predictors`, below.'))
E
time python tools/entry.py all entries/chu-2014 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/record.py <<'E'
import yaml
P='attempts/chu-2014-01.yaml'; R=yaml.safe_load(open(P)); O={o['claim']:o for o in R['outcomes']}
assert len(R['verifications'])==1
def rep(c,*prs):
    for a,b in prs:
        n=O[c]['notes']; assert n.count(a)==1,(c,a[:60],n.count(a)); O[c]['notes']=n.replace(a,b)
def add(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
rep('fig6hi-raw-peak-declines',("The effect has the paper's sign and size throughout and is significant in some variants only.","The effect has the paper's sign throughout and is significant in some variants only. Its size is outside the tolerance in some: r is -0.049 with Tag = 1, and -0.039 for the file's raw peak over the 428 flagged pairs with spikes."))
i=[n for n,x in enumerate(O['fig6hi-raw-peak-declines']['deviations']) if x.startswith('Assumed')][0]
O['fig6hi-raw-peak-declines']['deviations'][i]='Assumed: an effect that has the right sign in every variant and is significant in some of them is partial. The criterion has no rule for variants that disagree. By the deposited heights alone it would be not reproduced.'
rep('fig7-significant-fraction',('Of the recomputed counts only plus or minus 25 ms in one train on different channels (443) is within the tolerance.','Of the recomputed counts only those with shifts of up to 25 ms in one train are within the tolerance, and only on different channels (443) or with Tag = 1 (442).'))
rep('table1-cp-single-factor-variance',('The order of SF/phase/orientation and distance is the same in all pair sets and over five seeds.','With all pairs the order of SF/phase/orientation and distance is the same over five seeds. In the other two pair sets the two are nearly tied and SF/phase/orientation is above distance, by at most 0.17 points, at two of five seeds without same-channel pairs and at one of five with Tag = 1, and in both sets at the seed of table1-best-predictors. There the outcome would be partially reproduced.'))
rep('vertical-diagonal-distance',('Neither predicts strength (p 0.18 or higher).','In the five-factor model diagonal distance has p = 0.052 for CP, and 0.025 to 0.049 at the four other seeds. In the training fits neither predicts strength (p 0.18 or higher at all five seeds). The fit to all pairs is less clear: p = 0.031 for diagonal distance alone, and 0.058 and 0.051 for vertical distance alone and in the five-factor model.'),
 ('The z-test of the coefficient agrees (0.016 and 0.026), as does the fit to all pairs (p below 1e-6).','For vertical distance and CP the z-test of the coefficient agrees (0.016 and 0.026), as does the fit to all pairs (p below 1e-6).'),
 ('Four other seeds and the other pair sets agree.','At four other seeds vertical distance has p 0.0023 to 0.0042 alone and 0.0076 to 0.014 in the five-factor model, and diagonal distance alone p below 1e-4. The other pair sets agree. With recomputed correlations both distances predict CP and strength (p 0.009 or lower), and the outcome is the same.'))
rep('table3-reduced-model-variance',('Recomputed under the four readings of O6 the three-factor model explains 9.9 to 12.3% of CP and 4.8 to 5.8% of CS.','Recomputed under the four readings of O6 the three-factor model explains 9.9 to 12.3% of CP and 4.8 to 5.8% of CS. The 12.3%, with fixed windows and both trains jittered, is within the tolerance for CP (12.9, 1.29). CS is outside it in every reading, so the outcome would be the same.'))
rep('fig11ef-distance-adds-nothing',('The result holds for the deposited correlations.','The deposited values are not uniform either. Without the strengths under 0.0005 the paper\'s test still finds nothing at any of the five seeds (CS p 0.16 to 0.47), but the likelihood ratio test finds distance for CS (p = 0.031), and model selection keeps it.'))
add('fig11ad-order-of-factors',"With recomputed correlations the outcome is partial for the other part: STRF raises explained variance in all 15 subsets for both measures, and distance raises that of CS significantly in 2 of 5 subsets of three or more factors at the claim's seed.")
add('distance-equal-sampling',"With significance recomputed from the spikes distance alone predicts CP (median training p 0.023 to 0.047 over the four readings of O6 at the claim's seed, 0.0092 to 0.039 at the others), and the outcome would be not reproduced. In the five-factor model it is not significant (p 0.17 or higher).")
add('fig9bd-auc-above-shuffled',"With significance recomputed from the spikes the outcome is the same at every seed (at the claim's seed, shuffled 0.573 to 0.595 and 0.538 to 0.550).")
add('pair-cv-slightly-better','With significance recomputed from the spikes the gain is 2.1 to 3.3% over the readings of O6 and the seeds.')
add('table3-reduced-betas','With recomputed correlations none of the 6 coefficients is within tolerance.')
m=O['model-selection-three-factors']
new={}
for k,v in m.items():
    if k=='notes': new['assumed']=True
    new[k]=v
m.clear(); m.update(new)
rep('model-selection-three-factors',('Distance is dropped under every reading.','By the z-test of the coefficient over splits, reading (b) of O4, CP ends with STRF and color and CS with color alone, at all five seeds, so no model ends with the three tunings and the outcome would be not reproduced. Distance is dropped under every reading.'))
m['deviations'].append("Assumed: the p-value in the selection is that of the coefficient in a fit, as the criterion uses it. 2.4.9 does not say which p-value was used. The fit to all pairs and the training fits both give partially reproduced, the z-test over splits not reproduced.")
O['firing-rates']['deviations'][-1]+=' The outcome is not marked as assumed for that reason, though it depends on the reading.'
O['color-strongest-predictor']['deviations'].append('The two readings of the ranking differ. The criterion asks for the ranking under one of them, so no reading is assumed, though the outcome depends on it.')
O['fig6lm-cs-weak-decline']['deviations'].append("One matching reading is not taken as enough here, as it is for firing-rates. That rule is for a reported number that can be read in more than one way. This claim's criterion gives no number to match, and the transform is a method detail, for which the outcome is the one all readings give (docs/protocol.md, Author, step 1.6).")
F=R['findings']; f=[x for x in F if 'with cross-validation' in x['statement']]; assert len(f)==1; f=f[0]
a='table1-cs-single-factor-variance, cv-distance-single-factor and vertical-diagonal-distance.'; assert a in f['statement']
f['statement']=f['statement'].replace(a,'table1-cs-single-factor-variance, cv-distance-single-factor, vertical-diagonal-distance and model-selection-three-factors.')
R['verifications'][0]['reviewed']+=" What it could not check: whether recomputed CP and CS change the other model claims, whether tiny strengths drive the negative CS explained variance, and whether the unit depths are right (all three were added to the notebook in reply); which reading of the STRF similarity gives the listed values, since the similarities come precomputed; the supplement and all M2 results; and the numbers themselves."
G="I agree with all 54 stated outcomes, for M1 only."
N='No change.'
osign='OD sign: now has independent support from Figure 1D, r = +0.86 against −0.86 [41].'
o4='O4(a) p-values: the argument against O4(c) is sound.'
dep='Several outcomes would change with recomputed values, this one among them. These are disclosed in [157] and the notes. Keeping the authors\' values as primary is reasonable.'
six='Six model claims were not repeated on recomputed values, as [157] says, this one among them.'
V={
'sample-units-pairs':('README: "correlogram peaks match each unit to a sorted cluster on its channel." This holds for 67 of 68 units; the unit on channel 127 has none [3]. [0]: "The MD5 sum of the file read is that of `crcns-pvc5.zip`". [1] prints the published checksums only. No MD5 of the file read is computed.','The README now says 67 of the 68 units. The notebook now computes the MD5 of the zip as read, and it equals the published one.'),
'fig1de-od-depth':(osign,N),
'fig8-layer4-od':(osign,N),
'firing-rates':('Agree, if the protocol rule is as the record quotes it. `docs/protocol.md` was not among my materials. Only reading (b) matches, and its unit set is incomplete. The outcome depends on the reading chosen but is not marked. "One matching reading is enough" is applied here but not to `fig6lm-cs-weak-decline`; the record should say why.','The rule is quoted from docs/protocol.md, Reader, step 3. Not marked as assumed, because no reading was chosen: one match is enough under that rule. The conclusion, the summary and the deviation now say so, and say that the outcome depends on the reading. Why the rule does not apply to fig6lm-cs-weak-decline is stated there.'),
'fig7-significant-fraction':('Notes: "only plus or minus 25 ms in one train on different channels (443) is within the tolerance." The same reading restricted to Tag = 1 gives 442, also within [55].','The notes now give both counts.'),
'fig6hi-raw-peak-declines':('Agree. Notes: "The effect has the paper\'s sign and size throughout." The sign holds. The size does not: r = −0.049 in set (c), and −0.039 for the file\'s raw peak over the 428 pairs [58]. Both are outside −0.1 ± 0.05. That mixed variants count as partial is a judgement call, stated as such.','The notes, the conclusion and the assumption now claim the sign throughout and not the size, and give the two values outside the tolerance.'),
'fig6lm-cs-weak-decline':('Agree. The log result turns on the smallest strengths (p = 0.17, or 0.034 without those under 0.0002) [64]. The untransformed reading alone would give reproduced, and "one matching reading is enough" is applied to `firing-rates` but not here. The record should say why. The Figure 6L axis limit (about 0.0002) motivates one cut-off. I could not render the PDF this round, so I did not check it.','The conclusion and a deviation now say why: that rule is for a reported number, and this claim turns on an open method detail. The limit of 0.0002 is the lowest strength label in the text extracted from Figure 6L and 6M (paper/10.1016-j.visres.2014.01.008.txt), which the notebook now says.'),
'fig8-od-pair-types':('I withdraw my not_reproduced. One of the two parts holds in every configuration [45]. The claims file still misreads the paper. The paper says "many significant pairs are contra–contra"; the criterion asks for "the most".','No change of outcome. The claim is not changed by the author. The question to a reader is in questions/chu-2014.yaml and is still open; it now gives the verifier\'s round-2 view.'),
'fig8-depth':('All pairs as the pair set: sound, and shown to matter.',N),
'fig9bd-auc-above-shuffled':(six,'Repeated under the four readings of O6 at five seeds. The outcome would be the same.'),
'pair-cv-slightly-better':(six,'Repeated under the four readings of O6 at five seeds. The outcome would be the same.'),
'cs-explained-variance':('[160], Summary: "It stays below the paper\'s with recomputed correlations and without the smallest strengths, though it is then positive for strength." Without strengths under 0.0002 it is −1.41% [153]. It is positive only with the 0.0005 cut or recomputed strengths.','The summary now gives the value for each variant, with -1.4% without the strengths under 0.0002.'),
'cs-shuffled-near-chance':(dep,N),
'table1-od-non-significant':('Agree. The 3.5.4 quote is in the paper and supports the cross-validated test.',N),
'table1-cp-single-factor-variance':('Notes: "The order of SF/phase/orientation and distance is the same in all pair sets and over five seeds." True in [99]. In [105], at another claim\'s seed, sets (b) and (c) put SF/phase/orientation above distance, which would meet the partial rule. The margin in set (b) is 0.03 points. Set (a) is stable over all seeds shown.','Corrected. The five seeds are now run in all three sets. The order holds at every seed in set (a), and changes at two seeds in set (b) and one in set (c). The notes and the conclusion say so.'),
'table1-cs-single-factor-variance':(o4+' '+dep,N),
'table1-best-predictors':(dep,N),
'color-strongest-predictor':('It depends on the reading chosen but is not marked. [160], Summary: "an outcome that depends on the choice is marked as resting on an assumption." Not true of `color-strongest-predictor` [108].','Not marked, because the criterion asks for the ranking under one reading, so none was chosen. The summary, the conclusion and a deviation now say this, and that the outcome depends on the reading.'),
'cv-distance-single-factor':(o4+' '+dep,N),
'fig11ef-distance-adds-nothing':('[124]: "This holds for the deposited correlations only." The deposited values are not uniform either. Without strengths under 0.0005, the likelihood ratio test finds distance for CS (p = 0.031), and model selection keeps it [153]. The paper\'s own test still finds nothing at any of the five seeds [154]. The notes, the Summary and the README omit this. The main claim depends on whose correlations are used. The record, Summary and README say this openly.','Added to the conclusion, the notes, the summary, the table of variants and the README.'),
'fig11ad-order-of-factors':('[160], Summary: "The claims that rest on differences in that measure fail with it." Too general. `fig11ef-distance-adds-nothing` rests on such a difference and is reproduced. `fig11ad-order-of-factors` is partial. '+six,'The summary now names the outcome of each of these claims. The claim is repeated on recomputed values: it would stay partial, but the STRF part holds and distance adds to CS in 2 of 5 subsets.'),
'distance-equal-sampling':(six+' It bears on the role of distance.','Repeated under the four readings of O6. Distance alone then predicts CP (p 0.023 to 0.047), which would make the outcome not reproduced. The outcome stays on the deposited values. The conclusion, the notes and the table of variants say this.'),
'vertical-diagonal-distance':('[139] and notes: "Neither predicts strength (p 0.18 or higher)." True only of the training-fit p-values. The fit to all pairs gives p = 0.031 for diagonal distance alone and 0.051 to 0.058 for vertical [138]. "Four other seeds … agree" was checked only for vertical distance alone and CP. '+o4+' '+six+' It bears on the role of distance.','Corrected, with the p-values of the fit to all pairs. The four other seeds are now run for both distances, both models and both measures. Repeated on recomputed values, where both distances predict strength as well and the outcome would be the same.'),
'model-selection-three-factors':('Not marked, and its notes omit a reading. Under O4(b), CP ends with STRF and color only, and CS with color only [141]. No model then ends with the three tunings, so the outcome would be not_reproduced. The finding on undefined p-values also omits this claim from its list of affected outcomes. '+dep,'Marked as resting on an assumption, with the assumption stated as a deviation. The reading is in the notes and the conclusion, and is now run at five seeds, which agree. The claim is added to the finding.'),
'table2-likelihood-ratio':(dep,N),
'table3-reduced-model-variance':('[157]: "not reproduced", with no qualification. With "window, both" the CP value is 12.3% [153], inside 12.9 ± 1.29. CS still fails (4.8%), so the outcome need not change. The table and the notes should say so.','The table, the notes and the conclusion now say so.'),
'table3-reduced-betas':('20 fits: sound. '+six,'Repeated under the four readings of O6. The outcome would be the same.'),
}
assert set(V)<=set(O)
R['verifications'].append({'date':'2026-12-22','kind':'agent','by':R['verifications'][0]['by'],
'reviewed':'Round 2. The full executed notebook with its conclusions and summary, the helper module, the claims file, the record and the README, with the paper. The verifier did not download the data or re-run the notebook. It agreed with all 54 outcomes, so none is proposed to change. Where the report gives no reason of its own for a claim, the reason here is its general statement. It found no finding rated critical, and would raise none to critical. It noted that the record did not carry section C of its first report ("Could not check"), which is now under round 1. Numbers in square brackets are cells of the notebook it read. The report is transcripts/chu-2014/verifier-2-report.md.',
'results':[{'claim':c,'agrees':True,'outcome':o['outcome'],'reason':V[c][0] if c in V else G,'response':V[c][1] if c in V else N} for c,o in O.items()]})
open(P,'w').write(yaml.safe_dump(R,sort_keys=False,width=100,allow_unicode=True))
import collections; print(collections.Counter(o['outcome'] for o in R['outcomes']))
E
cp attempts/chu-2014-01.yaml $TMPDIR/w/rec.bak; python3 $TMPDIR/w/record.py; git diff --stat; git diff attempts | grep '^+' | grep -n "—\|rather"
```

```
Installed kernelspec registry-chu-2014 in executed/chu-2014/.venv/share/jupyter/kernels/registry-chu-2014
0 error(s)
pass  reproduce_chu_2014.ipynb  (1108 s)

real	18m42.745s
user	28m9.650s
sys	0m3.532s
Tue Dec 22 09:24:35 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent**

The clean run passed in 18.5 minutes with 0 errors. I'm now checking that every number I wrote matches the final outputs, and that the earlier outputs didn't change.

**Agent calls Bash**

```bash
git diff --no-index --stat /dev/null /dev/null; python3 - <<'E'
import json,os,re
T=os.environ['TMPDIR']
def out(c): return ''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]) if o.get('name')=='stdout')
new={c['id']:c for c in json.load(open('executed/chu-2014/reproduce_chu_2014.ipynb'))['cells']}
old=json.load(open(T+'/w/oldexec.ipynb'))['cells'] if os.path.exists(T+'/w/oldexec.ipynb') else None
txt=open(T+'/nb.txt').read(); norm=lambda s:[l for l in s.splitlines() if l.strip()]
oldlines=set(norm(txt)); 
for i,c in new.items():
    if c['cell_type']=='code':
        d=[l for l in norm(out(c)) if l not in oldlines]
        if d and i!='rev2-02': print('##',i,len(d)); print('\n'.join(x[:260] for x in d[:22]))
        for o in c['outputs']:
            if o.get('name')=='stderr': print('STDERR',i,''.join(o['text'])[:200])
r=out(new['rev2-02'])
def rng(pat,blocks=None):
    v=[float(x) for x in re.findall(pat,r)]; return len(v),min(v),max(v)
print('eq dist CP alone a',rng(r'distance CP \(1\) ([\d.e-]+)/')); 
s0=[float(x) for b in re.findall(r'seed \+0: order.*?\n(.*)',r) for x in re.findall(r'distance CP \(1\) ([\d.e-]+)/',b)]; print('claim seed',s0)
o=[float(x) for b in re.findall(r'seed \+\d000: order.*?\n(.*)',r) for x in re.findall(r'distance CP \(1\) ([\d.e-]+)/',b)]; print('others',min(o),max(o))
print('five',rng(r'distance CP \(5\) ([\d.e-]+)/')); print('gain',rng(r', \+([\d.]+)%'))
print(re.findall(r'within penetration ([\d.]+) .*?within row ([\d.]+)',r)[::5])
print([re.findall(r'CS distance raises|raises it at p < 0.05 in (\d) of 5',l) for l in r.splitlines() if 'seed +0: order' in l], re.findall(r'within tolerance \d of 6',r))
rc=r[r.index('== recomputed'):]
print('dist p max recomputed a/b',max(float(x) for l in rc.splitlines() if re.match(r'  (vertical|diagonal)',l) for m in re.findall(r'C[PS] p ([\d.e-]+)/([\d.e-]+)',l) for x in m[:1]), max(float(m[1]) for l in rc.splitlines() if re.match(r'  (vertical|diagonal)',l) for m in re.findall(r'C[PS] p ([\d.e-]+)/([\d.e-]+)',l)))
print(re.findall(r'\[\d+ of 400[^\]]*\]',r))
E
python tools/entry.py check entries/chu-2014 | tail -3; python tools/entry.py handover entries/chu-2014 | tail -3; git status --short | grep -v '^?? \.' ; ls tests; grep -n "rather\|—" entries/chu-2014/README.md entries/chu-2014/reproduce_chu_2014.ipynb questions/chu-2014.yaml | head; sed -n 58,90p entries/chu-2014/README.md; date -u
```

```
## c001 1
MD5 of the zip as read here: fa35a98fd8fb92165e1c5efe6b22809c
## c096 13
other seeds, mean EV and p reading a:
   set (a) seed +1000: SF/phase/ori minus distance -0.77; [('SF/phase/ori', -3.31, 0.0019), ('STRF', 3.81, 0.0), ('color', -0.25, 0.0), ('H distance', -2.55, 0.0041)]
   set (a) seed +2000: SF/phase/ori minus distance -0.24; [('SF/phase/ori', -2.48, 0.002), ('STRF', 3.85, 0.0), ('color', 0.32, 0.0), ('H distance', -2.24, 0.0038)]
   set (a) seed +3000: SF/phase/ori minus distance -0.42; [('SF/phase/ori', -2.86, 0.0041), ('STRF', 4.18, 0.0), ('color', 0.09, 0.0), ('H distance', -2.44, 0.0049)]
   set (a) seed +4000: SF/phase/ori minus distance -0.13; [('SF/phase/ori', -1.86, 0.0022), ('STRF', 4.66, 0.0), ('color', 1.0, 0.0), ('H distance', -1.72, 0.0043)]
   set (b) seed +1000: SF/phase/ori minus distance -0.48; [('SF/phase/ori', -3.52, 0.002), ('STRF', 2.96, 0.0), ('color', -0.57, 0.0), ('H distance', -3.05, 0.0112)]
   set (b) seed +2000: SF/phase/ori minus distance +0.07; [('SF/phase/ori', -2.7, 0.0027), ('STRF', 3.07, 0.0), ('color', 0.01, 0.0), ('H distance', -2.77, 0.0088)]
   set (b) seed +3000: SF/phase/ori minus distance -0.10; [('SF/phase/ori', -3.14, 0.0045), ('STRF', 3.33, 0.0), ('color', -0.28, 0.0001), ('H distance', -3.03, 0.0111)]
   set (b) seed +4000: SF/phase/ori minus distance +0.17; [('SF/phase/ori', -2.0, 0.0025), ('STRF', 3.93, 0.0), ('color', 0.74, 0.0001), ('H distance', -2.17, 0.0119)]
   set (c) seed +1000: SF/phase/ori minus distance -0.63; [('SF/phase/ori', -3.7, 0.0035), ('STRF', 3.05, 0.0), ('color', -0.49, 0.0), ('H distance', -3.08, 0.0096)]
   set (c) seed +2000: SF/phase/ori minus distance -0.06; [('SF/phase/ori', -2.92, 0.0033), ('STRF', 3.15, 0.0), ('color', 0.03, 0.0), ('H distance', -2.86, 0.0096)]
   set (c) seed +3000: SF/phase/ori minus distance -0.24; [('SF/phase/ori', -3.33, 0.0048), ('STRF', 3.37, 0.0), ('color', -0.24, 0.0001), ('H distance', -3.08, 0.0098)]
   set (c) seed +4000: SF/phase/ori minus dis
[... 72 more lines not kept]
```

**Agent**

Every number I wrote matches the final outputs, and nothing earlier changed. Last, the repository tests that might read these files, run in parallel.

**Agent calls Bash**

```bash
for t in readme_row protocol_pin reuse_targets replicates; do (timeout 80 python -m pytest -q -p no:cacheprovider tests/test_$t.py > $TMPDIR/w/t_$t 2>&1; echo "$t exit $?"; tail -2 $TMPDIR/w/t_$t) & done; wait; python3 - <<'E'
import json,yaml,jsonschema
from datetime import date
r=yaml.safe_load(open('attempts/chu-2014-01.yaml')); o={x['claim']:x['outcome'] for x in r['outcomes']}
v=r['verifications'][1]['results']; print(len(v), all(o[x['claim']]==x['outcome'] for x in v), len(r['findings']), any('proposed' in x for x in r['outcomes']))
E
git status --short | grep -v '^?? \.'
```

```
readme_row exit 1
reuse_targets exit 1
protocol_pin exit 1
replicates exit 1
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python: No module named pytest
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python: No module named pytest
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python: No module named pytest
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python: No module named pytest
54 True 16 False
 M attempts/chu-2014-01.yaml
 M entries/chu-2014/README.md
 M entries/chu-2014/pvc5.py
 M entries/chu-2014/reproduce_chu_2014.ipynb
 M questions/chu-2014.yaml
?? scripts
```

**Agent**

The round-2 revision is done and recorded, and no outcome changed. The verifier agreed with all 54, so nothing is under `proposed`: 15 reproduced, 13 partially reproduced, 12 not reproduced and 14 blocked, all for monkey M1 only. The clean re-run took 18.5 minutes and passed with 0 errors. The new numbers match the text, and all earlier outputs are unchanged.

## Corrected
- **Main claim (`fig11ef-distance-adds-nothing`):** the text now says the deposited values don't all agree. Without strengths under 0.0005, the paper's own test still finds no effect of distance. The likelihood ratio test does find one for correlation strength (p = 0.031), and model selection keeps distance.
- **`model-selection-three-factors`:** now marked as resting on an assumption. With the z-test p-values the outcome would be not reproduced.
- **Overstated sentences:** I fixed all 11 the report listed, in the notebook, record or README.
- **Round 1 record:** it now includes the verifier's "Could not check" list.

## Added
- An MD5 of the file as read, which equals the published one.
- More seeds for three claims. In `table1-cp-single-factor-variance`, the order of SF/phase/orientation and distance changes with the seed in two of the three pair sets, but not in the main one.
- The six model claims not yet repeated on correlations recomputed from the spikes. Five would keep their outcome. `distance-equal-sampling` would become not reproduced, because distance alone then predicts correlation probability (p = 0.023 to 0.047).

## Kept as it was
- **`firing-rates` and `color-strongest-predictor`:** not marked as assumptions, because one matching reading is enough for them. The text now says both depend on the reading, and why that rule doesn't cover `fig6lm-cs-weak-decline`.
- **Deposited correlations:** they still decide the outcomes, which the verifier called reasonable.

## Not done
- **`fig8-od-pair-types`:** the verifier again says the claims file misreads the paper. The question to a reader is still open in `questions/chu-2014.yaml`, and I did not change the claim.
- **Critical findings:** none is rated critical, so there was no review of one to record.
- **Repository tests:** not run, because `pytest` is not installed here. The entry's own checks passed.
- **Commit:** nothing is committed. `git status` also lists `scripts` and some dotfiles that I didn't create and that should be left out.

## End of run

33 turns, 38 minutes, $3.06 at API prices, result: success.
