# washington-2024 · author-revise-3 · run 52023406812

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/washington-2024 transcripts/washington-2024 | head -80; cat transcripts/washington-2024/verifier-3-report.md; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cd entries/washington-2024; cat README.md; find . -name '*.yaml' -o -name '*.yml' | xargs wc; grep -rn "proposed" --include=* . -l | head -20
```

```
<persisted-output>
Output too large (56.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95442925-a96e-43d1-af52-02c406a73c09/tool-results/b0a3jqhdh.txt

Preview (first 2KB):
Sat Dec 26 23:31:06 UTC 2026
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
[... 51 more lines not kept]
```

```
# Washington et al. (2024) from OpenNeuro ds005233

Tests the findings of [Washington et al. (2024)](https://doi.org/10.1073/pnas.2306029121) on
[OpenNeuro ds005233](https://openneuro.org/datasets/ds005233/versions/1.0.2), snapshot 1.0.2. It holds
resting-state fMRI of eight of the paper's nine pale spear-nosed bats and ultrasonic noise runs of six.

Of 40 claims, 2 are reproduced, 12 are partially reproduced, 6 are not reproduced and
20 are blocked. A change is proposed for four of them (three to blocked, one to not reproduced) and awaits a
third round of verification.

| Claim | Outcome | What was found |
|---|---|---|
| fig2a-fifteen-networks | Partially reproduced (rests on an assumption) | ACC and PCC-RSC-IC-Hpc have the two highest peaks and 9 of 15 labels are found, but this holds in 2 of 7 runs. Proposed: not reproduced |
| results-top-three-midline-bilateral | Partially reproduced (rests on an assumption) | Two of the three found, on the midline, more balanced than LAPC at one threshold of two; 4 of 7 runs agree |
| results-hippocampus-most-networks | Blocked: data missing | Region delineations not deposited |
| results-cingulate-most-cortical | Blocked: data missing | Region delineations not deposited |
| fig2b-dmln-node-overlap | Blocked: data missing | Region delineations not deposited |
| figs18-penetrance | Not reproduced (rests on an assumption) | 10 or 11 components reached by all bats, against 10, but one by only 3 of 8; rests on reading 7 of 9 as a proportion |
| tables1-tsnr | Not reproduced | Mean 46 against 139.74, similar order of bats |
| fig3-correlation-counts | Partially reproduced (rests on an assumption) | 26 positive and 4 negative pairs, 1 and 0 after FDR, against 24, 13, 10 and 6; 5 of 7 runs agree |
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; cat transcripts/washington-2024/verifier-3-report.md; git log --oneline | head -3; cat transcripts/washington-2024/author-revise-2-report.md
```

```
# Round 3 report: proposed changes of outcome

The attempt record proposes a change for four of its 40 claims. **I agree with three and disagree with one, `fig3-acc-lapc-connectivity`.**

| Claim | Stated → proposed | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| `fig2a-fifteen-networks` | partially_reproduced → not_reproduced | **Yes** | – | Partial needs ACC and PCC-RSC-IC-Hpc to be found with the two highest peaks. That holds in 2 of 7 runs and fails in 5 (cells 28, 29). In those five, the component labelled PCC-RSC-IC-Hpc peaks at 4.15 to 6.55. |
| `fig3-acc-lapc-connectivity` | partially_reproduced → blocked (other) | **No** | **partially_reproduced**, still marked seed-sensitive | The main run meets the partial criterion, and 4 of 7 runs give partial or better (cells 28, 29, 53). The open question is partial or reproduced, not whether the claim can be tested. |
| `fig3-pcc-rsc-lapc` | reproduced → blocked (other) | **Yes** | – | The criterion is met in the main run only (cells 28, 59). Four of 7 runs lack one of the networks, and the other two give negative means. The variants give partial, partial and not reproduced (cell 45). |
| `fig3-cgcn-mgb-negative` | not_reproduced → blocked (other) | **Yes** | – | MGB-Dien is found in 2 of 7 runs (cell 28). The variants disagree on its sign, so partial and not reproduced both stay possible in the other five (cells 29, 45, 95). |

If my outcomes are adopted, the tally is 1 reproduced, 11 partially reproduced, 6 not reproduced and 22 blocked. The author's figure for accepting all four (1, 10, 6, 23) is counted correctly.

## Checks common to all four

- **Numbers.** They come from the data. Each repeat redoes the nonlinear template step, anchoring, coregistration, resampling and ICA (cell 27). `judge_run` then applies the same code to every run. I read this code but did not run it.
- **Criteria.** `judge_run`, `judge` and `judge_negative` apply these four criteria as the claims file words them. I f
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p docs/protocol.md | cut -c1-900 | head -c 28000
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
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/washington-2024-01.yaml; head -c 28000 attempts/washington-2024-01.yaml
```

```
1563  17613 111007 attempts/washington-2024-01.yaml
schema_version: 3
id: washington-2024-01
datasets:
- archive: openneuro
  id: ds005233
  version: 1.0.2
  doi: 10.18112/openneuro.ds005233.v1.0.2
  relation: primary
paper: doi:10.1073/pnas.2306029121
date: 2026-12-26
entry: washington-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/washington-2024-01.yaml | head -c 28000
```

```
llow reading I-b, by peak position. A label counts as found when the component's peak lies
    within 1.5 mm of the paper's and its map is 1 or more at the paper's peak. The paper gives no such rule. Limits
    of 1.0 and 2.0 mm give 7 and 9 labels in place of 9. In the six repeats 1.0 mm leaves 4 to 6, and in the run the
    round 2 verifier reviewed it left 1. A mirrored peak is allowed for BG and Te-OC-IC, which Figures S4 and S10
    show with two lateral peaks. Reading I-a needs the authors' region delineations, which are not deposited.
  - Group ICA is written in Python with GIFT's documented defaults, not run in GIFT, whose version the paper does
    not give. Realignment is written in Python, not run in SPM12.
  - Assumption. MidCC-Amy was not found in the main analysis. What needs it is taken from the variants that find it,
    and what the main analysis can read stays as it is. The rule to use the variants was set before the outcomes were
    seen, and this way of applying it afterwards.
  - No measured values are recorded, since the values come from variants and the pair with RAPC is not tested.
  - The nonlinear registration enlarges rounding errors, and which networks the ICA finds changes with them. The arithmetic
    is held to AVX2 instructions so that the run repeats. The route was run seven times, the main run and six repeats
    from T2 poses shifted at random by about 1e-7 mm. The outcome stated is the main run's.
- claim: fig3-left-networks-not-interconnected
  outcome: not_reproduced
  notebook: reproduce_washington_2024.ipynb
  output: pairs-without-a-network
  assumed: true
  notes: PCC-PPC-RAC with LAPC has Z -0.153 and P = 0.040, against 0.1897 (tolerance 0.17), so the claim is not fully
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 attempts/washington-2024-01.yaml | head -c 28000
```

```
produce_washington_2024.ipynb
  output: jackknife
  notes: Eight of the nine jack-knife runs include Bat 4, whose resting-state run is missing. The one that can be
    formed, without Bat 4, is the main analysis here. Four of the eight connections are shown for it beside Table
    S3.
- claim: fig4c-noise-activation
  outcome: partially_reproduced
  notebook: reproduce_washington_2024.ipynb
  output: claim:fig4c-noise-activation
  assumed: true
  notes: With a 16 s silent start, noise raises the signal in two midbrain clusters placed alike on the two sides
    (G-b, V-a), with peak T 8.2 at (-20, -62, 6), k 667 and cluster P = 2.1e-5 FWE, and T 7.1 at (22, -60, 6), k 500
    and P = 1.8e-4. The left one reaches the cochlear nucleus ROI of its side. The paper has 7613 voxels, P = 5.27e-5
    and T 5.57. On the rebuilt T2 template the peaks lie in the upper back part of the midbrain, but without delineations
    they cannot be called inferior colliculus, so the outcome is partial. N2 and N1 give the same picture. A one-sample
    test over six bats (G-a) has no significant cluster at V-a. At T = 1 (G-b, V-b) one cluster of 13095 voxels, P
    = 6.6e-4, reaches the midbrain and the cochlear nucleus on both sides, but P-values at that height are not valid,
    since smooth noise gave a significant cluster in 78% of maps (4% at V-a). The outcome does not use it. With noise
    at scan 0 or after 32 s of silence, the placements the claims file names, the sign is reversed and the outcome
    would be not reproduced. A third cluster, not in the paper's account, lies at the top of the forebrain at (-12,
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +84001 attempts/washington-2024-01.yaml | head -c 28000
```

```
ready excluded: PCC-PPC-RAC averages 2.28 against
      0.66 ± 0.066 (cell 64). See problem 3. (Problem 3) Labelling uses only a single peak, and probably mislabels
      a component (`assign_labels`, `found`, cells 17–18). (Problem 7) The seed claims were run in N1 only (cells
      40–50).'
    response: Outcome unchanged. A mirrored peak is now allowed for Te-OC-IC. No component of N3 or of any variant
      meets the rule for it, component 11 of the first version included. The seed results of the component nearest
      to it are shown.
  - claim: figs23e-seed-overlap
    agrees: true
    outcome: partially_reproduced
    reason: Overlap 2+3 is the highest of the four for 0.4 mm ROIs, with means of 3.73 to 3.96, some within tolerance.
      Only 5 of 8 bats pass (cell 48). (Problem 7) The seed claims were run in N1 only (cells 40–50). (Problem 8)
      ROI size is ambiguous (cells 42–48).
    response: Outcome unchanged. The overlaps are now shown for every variant. The claim is judged on the two that
      find both networks. Both ROI sizes are shown.
  - claim: figs24-seed-occipital-control
    agrees: false
    outcome: partially_reproduced
    reason: Testable. The criterion gives partial when three of five ROIs behave. PCC-RSC (median 9 of 16), overlap
      2+3 (9) and PCC-PPC-RAC (5) do; MidCC-Amy (7) does not (cell 50). (Problem 2) Four claims are called blocked
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^### \|^## " docs/protocol.md; awk '/^## Author/{p=1} p' docs/protocol.md | grep -n -i "proposed\|seed_sensitive\|round 3\|round-3\|verifier-3\|revise-3" ; grep -n "blocked_by" docs/protocol.md schemas/*attempt* | cut -c1-300 | head -30; sed -n '/### 6. Respond\|### 6\. .*verif/,$p' docs/protocol.md | tail -n 130
```

```
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
811:### Round 3: proposed changes
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open('entries/washington-2024/reproduce_washington_2024.ipynb'))
c=nb['cells'];print(len(c), len(json.dumps(nb)), nb['metadata'])
import re
for i,x in enumerate(c):
    s=''.join(x['source'])
    if x['cell_type']=='markdown' and i not in () : print(f'=== {i} md {x.get("id")} {x["metadata"]}\n{s}')
    else: print(f'=== {i} code {x.get("id")} {x["metadata"].get("tags")} {len(s)} chars: {s[:150]!r}')
E
python3 $TMPDIR/dump.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
386  8983 53896 /tmp/claude-1001/nb.txt
98 118105 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
=== 0 md c000 {}
# Resting-state networks of the pale spear-nosed bat: Washington et al. (2024)

Tests the findings of Washington et al. (2024), "Auditory cortical regions show resting-state functional connectivity with the default mode-like network in echolocating bats", PNAS, [doi:10.1073/pnas.2306029121](https://doi.org/10.1073/pnas.2306029121), on [OpenNeuro ds005233](https://openneuro.org/datasets/ds005233/versions/1.0.2), snapshot 1.0.2 (doi:10.18112/openneuro.ds005233.v1.0.2).

Version. The paper cites another accession, ds005229 version 1.0.0, which OpenNeuro does not let the public read. No version of ds005233 is cited, so the newest published one is pinned. Snapshots 1.0.0 and 1.0.1 hold the same images, with the same checksums, and differ only in `CHANGES` and `dataset_description.json`.

Text. The claims file was written from the open access text of the version of record and its SI Appendix, with the supplement's figures read as images. Methods it leaves open were looked up in the same text. The paper links no analysis code.

Files are streamed into memory from the snapshot. Nothing is downloaded to disk. The methods and where each comes from are in the docstring of `batfmri.py`.

| Claim | Tested here |
|---|---|
| `fig2a-fifteen-networks` | Tested |
| `results-top-three-midline-bilateral` | Tested |
| `results-hippocampus-most-networks` | Blocked, region delineations not deposited |
| `results-cingulate-most-cortical` | Blocked, region delineations not deposited |
| `fig2b-dmln-node-overlap` | Blocked, region delineations not deposited |
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29000
```

```
e found in 3 of the 7 runs. The other two of those give negative means, -0.120 (P 0.086) and -0.146 (P 0.0495), which is not reproduced. In the remaining four LAPC or PCC-RSC-IC-Hpc is missing, and the variants disagree about what would then follow (P 0.53 and 0.34 in N1, which would be partial, and Z 0.280 in N2 without voxelwise detrending, above the tolerance). The verifier would call the claim not reproduced, on an executed copy with Z -0.010. That is also what two of the three runs that can test it give. By the rule set before the repeats were seen, a claim that most runs cannot test is blocked.
=== 61 md c047 {}
## fig3-midcc-amy-correlations

> MidCC-Amy correlates positively with LAPC (0.1823, surviving FDR), more weakly with RAPC (0.1451) and BG (0.1185), and negatively with IC-SC (-0.1856, surviving FDR).
=== 62 code c048 ['claim:fig3-midcc-amy-correlations'] 139 chars: 'for b, v, t in (("LAPC", 0.1823, .09), ("RAPC", 0.1451, .12), ("BG", 0.1185, .11), ("IC-SC", -0.1856, .09)):\n    show("MidCC-Amy", b, v, t)'
=== 63 md c049 {}
**Result: not reproduced.** MidCC-Amy was not found in the main analysis, so none of the four pairs can be read there. Three variants find it, and all fail the criterion: the pair with LAPC is not significant in any of them (P 0.053 to 0.25), and the pair with IC-SC is weak (Z -0.044 and -0.020 in N1). In three of the repeats MidCC-Amy is found. Its pair with LAPC is then 0.143 to 0.161, within tolerance, but its pair with IC-SC is positive (0.168 and 0.224) in the two that find it, against -0.1856. All seven runs give not reproduced.
=== 64 md c050 {}
## Seed-based connectivity

The cochlear nucleus is not delineated in the dataset, so its ROIs are placed at the strongest response to the noise in the ventrolateral brainstem of each side. The noise runs were fitted for that purpose above, as deposited after smoothing by 0.8 mm, and are used again below. Their first-level maps are carried to the rebuilt template like the rest runs (N
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/nb.txt | head -c 29000
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
awk '/^## Author/{p=1} p' docs/protocol.md | sed -n '1,16p;95,175p;200,300p'
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

   selection (too few units under the claim's own rule) is decided once the
   selection is made. Give the main reason under
   `blocked_by` and any others in the notes:
   - `data_missing`: something the claim needs is not in the dataset and
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## Author/{p=1} p' docs/protocol.md | sed -n '300,480p'; ls -la executed executed/* summaries | head -40; cat tools/entry.py | head -60; sed -n 250,420p schemas/attempt.schema.json
```

```
copies, say so, and execute nothing; `--fresh` executes all the same. A run of
yours starts with the executed copies of the entry as it is, when a run of it
was kept, so a session that changes nothing in the entry need not run it
again. Any edit to the entry makes the next `run` a real one.

### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
c=json.load(open('entries/washington-2024/reproduce_washington_2024.ipynb'))['cells']
for i in (28,29,32,45,95): print('=====',i,c[i].get('outputs') and 1); print(''.join(c[i]['source']))
E
grep -n "def assign_labels" -A45 entries/washington-2024/batfmri.py; grep -n "def judge" -A40 entries/washington-2024/batfmri.py | head -150; git status --short | head; git check-ignore executed; grep -rln "washington-2024" --include=* . --exclude-dir=node_modules --exclude-dir=.git | head -40
```

```
===== 28 []
print("How far each repeat's warp lies from the main run's (mm, mean over the brain), per bat:")
print(pd.DataFrame({r["name"]: r["moved"] for r in RUNS[1:]}).round(3).to_string())
print("\nLabels found in each run:")
has = lambda r, n: found(r["g"]["labels"]["peak"][n])
t = pd.DataFrame({r["name"]: {n: "found" if has(r, n) else "." for n in NETWORKS} | {"total": sum(has(r, n) for n in NETWORKS)} for r in RUNS})
t["runs"] = [sum(has(r, n) for r in RUNS) for n in NETWORKS] + [""]; print(t.to_string())
print("\nLabels found with a distance limit of 1.0, 1.5 and 2.0 mm:", {r["name"]: tuple(sum(found(r["g"]["labels"]["peak"][n], q) for n in NETWORKS) for q in (10, 15, 20)) for r in RUNS})
print("\nThe three components with the highest peaks in each run: label (? not found), peak position (scaled mm), Z:")
for r in RUNS:
    l = r["g"]["labels"]["peak"]; print(f"   {r['name']:10s}", "; ".join(f"{n}{'' if has(r, n) else '?'} {tuple(l[n]['peak'])} {r['g']['rez'][l[n]['comp']]:.2f}" for n in sorted(NETWORKS, key=lambda n: -r["g"]["rez"][l[n]["comp"]])[:3]))
print("\nPeak Z of the three midline networks (? not found); pairs with P < 0.05, positive and negative, then after FDR; components reached by all 8 bats and the fewest bats, at Z = 2 and Z = 1:")
for r in SEEDED[1:] + RUNS:
    x = r["x"]; print(f"   {r['name']:10s}", "  ".join(f"{n} {v:5.2f}{'' if has(r, n) else '?'}" for n, v in x["peaks"].items()), "| pairs", x["counts"], "| penetrance", x["penetrance"][2], x["penetrance"][1])
print("\nMean Z and P of the pairs named by the claims, where both networks are found (* survives FDR over the 105 pairs):")
PAIRS = [("ACC", "PCC-RSC-IC-Hpc"), ("ACC", "LAPC"), ("PCC-RSC-IC-Hpc", "LAPC"), ("PCC-RSC-IC-Hpc", "IC-SC"), ("ACC", "PCC-PPC-RAC"), ("PCC-RSC-IC-Hpc", "PCC-PPC-RAC"), ("PCC-RSC-IC-Hpc", "BG-Hpc-LAC"), ("ACC", "BG-Hpc-LAC"), ("ACC", "IC-SC"),
         ("MidCC-Amy", "LAPC"), ("MidCC-Amy", "BG"), ("MidCC-Amy", "IC-SC"), ("ACC", "MidCC-Amy"), ("PCC-PPC-RAC", "BG
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
c=json.load(open('executed/washington-2024/reproduce_washington_2024.ipynb'))['cells']
for i in (28,29,32,45,22,95):
    print('=====',i)
    for o in c[i]['outputs']:
        print(''.join(o.get('text','')) or list(o.get('data',{})))
print(''.join(c[21]['source'])[:2100]); print(''.join(''.join(o.get('text','')) for o in c[21]['outputs'])[:6000])
E
cat executed/washington-2024/result.json executed/washington-2024/.clean-run.json
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95442925-a96e-43d1-af52-02c406a73c09/tool-results/b225uv2wq.txt

Preview (first 2KB):
===== 28
How far each repeat's warp lies from the main run's (mm, mean over the brain), per bat:
   repeat 1  repeat 2  repeat 3  repeat 4  repeat 5  repeat 6
1     0.014     0.011     0.032     0.029     0.020     0.009
2     0.102     0.095     0.076     0.066     0.053     0.137
3     0.013     0.011     0.018     0.023     0.019     0.008
5     0.030     0.019     0.021     0.026     0.024     0.013
6     0.009     0.009     0.025     0.029     0.020     0.016
7     0.017     0.018     0.021     0.030     0.029     0.009
8     0.012     0.011     0.027     0.028     0.018     0.010
9     0.012     0.010     0.018     0.024     0.019     0.009

Labels found in each run:
                 main repeat 1 repeat 2 repeat 3 repeat 4 repeat 5 repeat 6 runs
ACC             found    found    found    found    found    found    found    7
PCC-RSC-IC-Hpc  found    found    found    found    found        .    found    6
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
p='attempts/washington-2024-01.yaml';s=open(p).read();d=yaml.safe_load(s)
for w in range(100,130):
    o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)
    if o==s: print('identical at',w)
import glob
n=m=a=dv=ss=0
for f in glob.glob('attempts/*.yaml'):
    try: q=yaml.load(open(f),Loader=yaml.CSafeLoader)
    except Exception: continue
    for x in q.get('outcomes',[]):
        if x['outcome']=='blocked': n+=1; m+='measured' in x; dv+='deviations' in x; ss+=bool(x.get('seed_sensitive'))
print(n,m,dv,ss)
E
grep -n "proposed\|measured\|seed_sens" tools/*.py | head -40; grep -rln "Round 3" attempts | head -3; cat docs/agents/author-revise-3.md 2>/dev/null; grep -n "washington-2024" -r README.md docs queue papers summaries site 2>/dev/null | cut -c1-200| head; date -u
```

```
identical at 112
7186 60 441 3
tools/agent_run.py:6:    python tools/agent_run.py proposals ROLE PAPER        # "true" if the attempt has proposed changes
tools/agent_run.py:16:author-revise-3, the third round that settles changes proposed after the second. A repeat attempt
tools/agent_run.py:367:    """The claims of the paper's latest attempt that carry a proposed change of outcome."""
tools/agent_run.py:369:    return [o["claim"] for o in (found[0]["outcomes"] if found else []) if o.get("proposed")]
tools/build_site.py:435:                "proposed": o.get("proposed"),
tools/build_site.py:2076:    The notes are the agent's account of what it measured and mostly open with the result, so this line lets a
tools/build_site.py:2127:    if o.get("proposed"):
tools/build_site.py:2128:        tags += (f'<span class="tag">change to {e(OUTCOMES[o["proposed"]["outcome"]][0].lower())} '
tools/build_site.py:2129:                 f'proposed</span>')
tools/build_site.py:2131:    if o.get("proposed"):
tools/build_site.py:2133:                  f'{e(OUTCOMES[o["proposed"]["outcome"]][0].lower())}. {e(squash(o["proposed"]["reason"]))}</p>')
tools/build_site.py:4320:     "it agrees with each outcome. The author revises once more. Any change of outcome proposed after this goes to a "
tools/entry.py:447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
tools/replicates.py:10:revision committed, and its third when the second left proposed changes (as chain.sh decides). One still going is
tools/replicates.py:55:    return "author-revise-3" in done or not any(o.get("proposed") for o in rec["outcomes"])
attempts/fiorilli-2024-01.yaml
attempts/wimmer-2023-01.yaml
attempts/li-2022-01.yaml
[... 11 more lines not kept]
```

**Agent**

Before I edit, I'm checking the executed tables, the record checker's rules, and how other attempts recorded round 3.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95442925-a96e-43d1-af52-02c406a73c09/tool-results/b225uv2wq.txt; head -c 22000 $f | tail -c +2000
```

```
7        7       10        9        9        8     

Labels found with a distance limit of 1.0, 1.5 and 2.0 mm: {'main': (7, 9, 9), 'repeat 1': (5, 7, 9), 'repeat 2': (4, 7, 9), 'repeat 3': (5, 10, 11), 'repeat 4': (4, 9, 10), 'repeat 5': (6, 9, 10), 'repeat 6': (6, 8, 8)}

The three components with the highest peaks in each run: label (? not found), peak position (scaled mm), Z:
   main       PCC-RSC-IC-Hpc (2, -36, 40) 15.56; ACC (2, -6, 40) 12.71; CG-CN-LL? (2, -68, 30) 7.94
   repeat 1   PCC-PPC-RAC? (2, -36, 40) 15.09; ACC (2, -6, 40) 12.90; CG-CN-LL? (2, -68, 30) 8.19
   repeat 2   SC-CG-Hpc? (2, -36, 40) 15.15; ACC (2, -6, 40) 13.10; CG-CN-LL? (2, -68, 30) 8.07
   repeat 3   MidCC-Amy (2, -36, 40) 15.48; ACC (2, -6, 40) 12.69; CG-CN-LL (2, -70, 30) 7.79
   repeat 4   PCC-RSC-IC-Hpc (2, -36, 40) 15.53; ACC (2, -6, 40) 12.98; CG-CN-LL (2, -70, 30) 7.58
   repeat 5   MidCC-Amy (2, -36, 40) 15.49; ACC (2, -6, 40) 12.64; CG-CN-LL? (2, -68, 30) 7.99
   repeat 6   MidCC-Amy (2, -36, 40) 15.07; ACC (2, -6, 40) 13.04; CG-CN-LL? (2, -68, 30) 8.13

Peak Z of the three midline networks (? not found); pairs with P < 0.05, positive and negative, then after FDR; components reached by all 8 bats and the fewest bats, at Z = 2 and Z = 1:
   seed +1000 ACC 12.71  PCC-RSC-IC-Hpc 15.56  MidCC-Amy  7.18? | pairs [26, 4, 1, 0] | penetrance (10, 3) (11, 3)
   seed +2000 ACC 12.71  PCC-RSC-IC-Hpc 15.56  MidCC-Amy  7.18? | pairs [26, 4, 1, 0] | penetrance (10, 3) (11, 3)
   seed +3000 ACC 12.71  PCC-RSC-IC-Hpc 15.56  MidCC-Amy  7.18? | pairs [26, 4, 1, 0] | penetrance (10, 3) (10, 3)
   seed +4000 ACC 12.71  PCC-RSC-IC-Hpc 15.56  MidCC-Amy  7.18? | pairs [27, 4, 1, 0] | penetrance (10, 3) (11, 3)
   main       ACC 12.71  PCC-RSC-IC-Hpc 15.56  MidCC-Amy  7.18? | pairs [26, 4, 1, 0] | penetrance (10, 3) (11, 3)
   repeat 1   ACC 12.90  PCC-RSC-IC-Hpc  5.32  MidCC-Amy  5.30? | pairs [26, 4, 9, 1] | penetrance (11, 6) (12, 7)
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95442925-a96e-43d1-af52-02c406a73c09/tool-results/b225uv2wq.txt; tail -c +22000 $f
```

```
+0.54 (+0.64), with N1's MidCC +0.62 (+0.61)
N2, no voxelwise detrending  MidCC-Amy       not found peak (-28, -36, 12), Z  4.65, 3.8 mm from PCC-RSC and 4.8 mm from MidCC | r in time (in space) with N1's PCC-RSC +0.02 (+0.04), with N1's MidCC +0.03 (+0.07)
N1, no voxelwise detrending  PCC-RSC-IC-Hpc  found     peak (2, -46, 34), Z 13.70, 0.4 mm from PCC-RSC and 2.4 mm from MidCC | r in time (in space) with N1's PCC-RSC +0.96 (+0.94), with N1's MidCC +0.10 (+0.15)
N1, no voxelwise detrending  MidCC-Amy       found     peak (2, -36, 50), Z  8.14, 2.0 mm from PCC-RSC and 0.8 mm from MidCC | r in time (in space) with N1's PCC-RSC +0.10 (+0.09), with N1's MidCC +0.88 (+0.91)

===== 95
Pairs for the claims that need a network this run did not find (labels forced on the nearest component; not results):
PCC-RSC-IC-Hpc <-> PCC-PPC-RAC: Z +0.2488 +- 0.132, P 0.0029 | paper +0.2782 | FDR False
     bats {1: 0.15, 2: 0.08, 3: 0.46, 5: 0.47, 6: 0.23, 7: 0.12, 8: 0.12, 9: 0.35} 
     seeds: Z 0.2488 to 0.2499, P 0.0028 to 0.0029 | other label rule Z +0.081 P 0.211
     main run and six repeats: both networks found in 3 of 7; Z +0.138 to +0.249, P 0.0029 to 0.0891, below 0.05 in 2
     variants: N2 Z -0.038 P 0.4912 [not found]; N1 Z +0.256 P 0.0004 FDR; N3, no detr. Z +0.211 P 0.0137 [not found]; N2, no detr. Z -0.029 P 0.6745 [not found]; N1, no detr. Z +0.260 P 0.0057
PCC-RSC-IC-Hpc <-> BG-Hpc-LAC: Z -0.0196 +- 0.082, P 0.5883 | paper +0.2631 | FDR False  [a network was not found]
     bats {1: 0.11, 2: -0.16, 3: 0.1, 5: -0.11, 6: -0.06, 7: -0.01, 8: 0.05, 9: -0.06} 
     seeds: Z -0.0202 to -0.0194, P 0.5766 to 0.5908 | other label rule Z -0.021 P 0.747
     main run and six repeats: both networks found in 4 of 7; Z -0.052 to +0.195, P 0.0194 to 0.1425, below 0.05 in 3
     variants: N2 Z +0.087 P 0.1925 [not found]; N1 Z +0.201 P 0.0378 [not found]; N3, no detr. Z -0.024 P 0.5610 [not found]; N2, no detr. Z +0.202 P 0.0004 FDR; N1, no detr. Z +0.122 P 0.0399 [not found]
ACC 
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 415,460p tools/entry.py; grep -n "Round 3" -B6 -A25 attempts/fiorilli-2024-01.yaml attempts/wimmer-2023-01.yaml| head -90; for f in $(grep -rl "Round 3" attempts); do python3 - $f <<'E'
import yaml,sys
d=yaml.safe_load(open(sys.argv[1]))
for o in d['outcomes']:
    if o.get('proposed'): print(sys.argv[1],o['claim'],o['outcome'],o['proposed'])
    if o['outcome']=='blocked' and 'measured' in o: print(sys.argv[1],'blocked+measured',o['claim'])
E
done
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95442925-a96e-43d1-af52-02c406a73c09/tool-results/ba9wlizlr.txt

Preview (first 2KB):
            seen.add(number)
        # A verification round's review of a finding points at the finding by its number in the record.
        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
            for item in rnd.get("findings") or []:
                if item["finding"] > len(attempt.get("findings") or []):
                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
                                        f"has {len(attempt.get('findings') or [])} findings")
        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
        agreed = {}
        for rnd in (attempt.get("verifications") or [])[1:]:
            for r in rnd["results"]:
                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
        kinds = lookup(kinds_by_target, attempt) or {}
        for outcome in attempt.get("outcomes", []):
            # A claim on data in another archive names where they are, so it is never blocked for missing data,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95442925-a96e-43d1-af52-02c406a73c09/tool-results/ba9wlizlr.txt; tail -c +2000 $f | head -c 12000; grep "blocked+measured\|'reason'" $f | cut -c1-1200 | tail -c 9000; date -u
```

```
"list them under `inputs`")
            if outcome.get("blocked_by") == "dataset_missing" and not attempt.get("missing_datasets"):
                report.error(where, f"claim {outcome.get('claim')!r} is blocked for a missing dataset; list the "
                                    "dataset under `missing_datasets`, with why it could not be used")
            verified = agreed.get(outcome.get("claim"))
            if verified and outcome.get("outcome") != verified:
                report.error(where, f"claim {outcome.get('claim')!r} is {outcome.get('outcome')!r}, but the last "
                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
                                    "and verify it in another round")
            # Only the latest attempt is held to the claims file as it is now: a later reading of the paper may
            # drop or rename a claim that an earlier attempt tested (tingley-2018, 2026-11-16).
            if outcome.get("claim") not in known and path == mine[-1]:
                report.error(path.relative_to(ROOT), f"claim {outcome.get('claim')!r} is not in the claims file")
            notebook = outcome.get("notebook")
            # A claim that was tested names the notebook that tested it. One whose outcome changed from blocked
            # in a late revision can be left without (andrews-2024, 2026-11-13): the site then lists it with the
            # claims no notebook tests.
            if outcome.get("outcome") != "blocked" and not notebook:
                report.error(path.relative_to(ROOT), f"claim {outcome.get('claim')!r} is {outcome.get('outcome')!r} "
                             "and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)")
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
c=json.load(open('entries/washington-2024/reproduce_washington_2024.ipynb'))['cells']
for i in (27,43): print('=====',i); print(''.join(c[i]['source']))
E
cd entries/washington-2024; grep -n "assign_labels\|^BILATERAL\|^NETWORKS\|\"mean\"\|mean=" batfmri.py; grep -n "^def hash\|def .*hash" -A25 ../../tools/entry.py | head -60; grep -n "^def ica_run" -A45 batfmri.py; ls ../../executed/washington-2024/.venv/bin | head -30; nproc
```

```
===== 27
def fdr_of(r):
    a = bf.all_pairs(r); return {frozenset((int(i), int(j))): bool(f) for i, j, f in zip(a[0], a[1], a[4])}
def noise_facts(Q):
    """The three noise claims on one set of maps, 16 s of silence first, fixed effects at p < 0.001 (G-b, V-a)."""
    _, t, df = Q.ffx(16.0); f_f = bf.fwhm_from_lambda(np.mean([GLM1[b][16.0]["smooth"] for b in NOISE_BATS], 0)); u = stats.t.isf(.001, df)
    up, down = ([c for c in bf.cluster_table(s * t, Q.mask, df, f_f, u)[0] if c["p_fwe"] < .05] for s in (1, -1))
    mid = [c for c in up if np.linalg.norm(np.array(c["peak"]) - [0, -60, 6]) < 25]; lat = [c for c in down if abs(c["peak"][0]) >= 36]
    gx = Q.x; z = (np.abs(gx[:, 0]) >= 36) & (gx[:, 1] > -60) & (gx[:, 1] < 0) & (gx[:, 2] > 0)
    peak = gx[np.where(z, -t, -np.inf).argmax()]; v = np.array([bar(b, peak, 2, 8, Q) for b in NOISE_BATS])
    full = v.mean() < 0 and (v < 0).sum() / 6 >= 7 / 8
    out = {"fig4c-noise-activation": "partial" if mid else "not reproduced", "fig4d-noise-deactivation": "partial" if lat else "not reproduced",
           "figs31-noise-deactivates-auditory-cortex": "reproduced" if full else "partial" if v.mean() < 0 else "not reproduced"}
    return out, dict(mid=[(tuple(c["peak"]), round(c["t"], 1)) for c in mid], lat=[(tuple(c["peak"]), round(c["t"], 1)) for c in lat], bars=v, peak=tuple(int(q) for q in peak))
def bar(bat, centre, radius, shift, Q):
    """Mean of the block average from 6 to 12 s after onset less its value at onset; shift 8 scans when silence comes first."""
    m = np.linalg.norm(xyz - np.asarray(centre), axis=1) <= radius
    a = np.r_[Q.fits[bat]["avg"][m & Q.fits[bat]["ok"]].mean(0)][1:]          # scans 0..15 of the 32 s cycle
    a = np.roll(a, -shift)
    return a[3:7].mean() - a[0]
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/washington-2024/entry.yaml | head -23
cat > $TMPDIR/nbedit.py <<'E'
import json
P='entries/washington-2024/reproduce_washington_2024.ipynb'
raw=open(P).read(); nb=json.loads(raw)
fmt=[(i,a,n) for i in (1,2,None) for a in (0,1) for n in ('','\n') if json.dumps(nb,indent=i,ensure_ascii=bool(a))+n==raw]
assert fmt,'format'
C=nb['cells']
def setsrc(i,s): C[i]['source']=s.splitlines(True) if isinstance(C[i]['source'],list) else s
def src(i): return ''.join(C[i]['source'])
def rep(i,*prs):
    s=src(i)
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a[:70]); s=s.replace(a,b)
    setsrc(i,s)
rep(0,('| `fig3-pcc-rsc-lapc` | Tested |','| `fig3-pcc-rsc-lapc` | Blocked, most of the seven runs do not find both networks, and the runs that do disagree |'),
      ('| `fig3-cgcn-mgb-negative` | Tested |','| `fig3-cgcn-mgb-negative` | Blocked, most of the seven runs do not find MGB-Dien, and the variants disagree about its sign |'))
rep(26,("When it is not the outcome stated after round 1, a change is proposed. When no outcome has more than half, this preparation cannot decide the claim, and blocking it is proposed. The outcomes themselves stay as stated until a third round of verification has reviewed the proposals.",
"When it was not the outcome stated after round 1, a change was proposed. When no outcome had more than half, blocking the claim was proposed. The rule is this attempt's own and is not in the claims file. A third round of verification reviewed the four proposals. Three were accepted, and those claims now have the outcome most runs give. The fourth was not, and that claim keeps the outcome of the main run, as every other claim does."))
rep(28,("print(\"\\nPeak Z of the three midline networks","""from scipy.optimize import linear_sum_assignment
def posterior(r):
    \"\"\"Peak and distances (mm) of the component labelled PCC-RSC-IC-Hpc, and how much longer the total distance of all 15 labels gets if the highest component has that label.\"\"\"
    G, n = r["g"], "PCC-RSC-IC-Hpc"; pk = G["xyz"][G["mean"].argmax(1)]; at = {m: np.array(bf.EXPECTED_PEAKS[m][0], float) for m in NETWORKS}
    d = np.array([np.min([np.linalg.norm(pk - at[m] * [s, 1, 1], axis=1) for s in ((1, -1) if m in bf.BILATERAL else (1,))], 0) for m in NETWORKS])
    cost = np.minimum(d, 40); total = lambda c: c[linear_sum_assignment(c)].sum(); i, top = NETWORKS.index(n), int(G["rez"].argmax())
    fixed = cost.copy(); fixed[i] = 1e4; fixed[i, top] = cost[i, top]; c = G["labels"]["peak"][n]["comp"]
    return tuple(int(q) for q in pk[c]), d[i, c] / 10, d[NETWORKS.index("MidCC-Amy"), c] / 10, (total(fixed) - total(cost)) / 10
print("\\nThe component labelled PCC-RSC-IC-Hpc in each run (? not found): peak, distance from the paper's PCC-RSC-IC-Hpc and MidCC-Amy (mm), and the total distance added if the highest component of the run had this label (mm, 0 where it has):")
for r in RUNS:
    a, b, c, e = posterior(r); print(f"   {r['name']:10s} {a}{'' if has(r, 'PCC-RSC-IC-Hpc') else '?'} {b:.2f} {c:.2f} | added {e:.2f}")
print("\\nPeak Z of the three midline networks"""))
s=src(30); k=s.index("With it the four proposals below would stay as they are.")
s=s.replace("With it the four proposals below would stay as they are.","With it the rule gives the same result for all four.")
k=s.index("By the rule above the stated outcome is not what most runs give")
s=s[:k]+"""By the rule above the outcome of the main run is not what most runs give for four claims. These are `fig2a-fifteen-networks` (not reproduced in 5 of 7), `fig3-cgcn-mgb-negative` (blocked in 5 of 7), `fig3-pcc-rsc-lapc` (blocked in 4 of 7) and `fig3-acc-lapc-connectivity` (no outcome in more than half). A change was proposed for each.

**What the third round decided.** The verifier agreed with the first three, and they are changed. It did not agree with blocking `fig3-acc-lapc-connectivity`. The rule treats partial and reproduced as unrelated outcomes, but they are ordered, and 4 of the 7 runs give partial or better. That claim stays partially reproduced, and the proposal stays on record.

Counted as "partial or better", one other claim would have a majority that the rule does not see. It is `fig3-icsc-bghpclac-connectivity`, with 5 of 7. It stays blocked, for the reasons given in its paragraph near the end. The rule also has a limit the verifier named. All seven runs fall back on the same four N1 and N2 variants when a network is missing, so they are not fully independent."""
setsrc(30,s)
setsrc(33,"""**Result: not reproduced.** The condition for a partial result, that ACC and PCC-RSC-IC-Hpc are found with the two highest peaks, holds in 2 of the 7 runs and fails in 5. In those five the component labelled PCC-RSC-IC-Hpc peaks at 4.15 to 6.55 only. The main run is one of the two that meet it. There the two networks have the two highest peaks in reversed order (12.71 for ACC, within tolerance of 11.7, and 15.56 for PCC-RSC-IC-Hpc, above 11). Nine of 15 labels find a component, and MidCC-Amy is not one of them. The outcome was partially reproduced until the third round, in which the verifier agreed with the change.

**What fails is the identity of the posterior component, not the presence of two dominant midline components.** In every one of the seven runs the highest peak of all lies at the same place, (2, -36, 40), with Z 15.07 to 15.56, and ACC has the second highest, 12.64 to 13.10. That place is 1.4 mm from the paper's position for PCC-RSC-IC-Hpc and 1.3 mm from that for MidCC-Amy. The label rule gives each label to one component so that the total distance is least, and in those five runs it gives PCC-RSC-IC-Hpc to a weaker component, which counts as found in four. The strong one is then called MidCC-Amy (repeats 3, 5 and 6), or PCC-PPC-RAC or SC-CG-Hpc, neither of which counts as found (repeats 1 and 2). The `repeats` output gives the place of the component labelled PCC-RSC-IC-Hpc in each run, and how much total distance it would add to give that label to the strong one.

If the strong component were called PCC-RSC-IC-Hpc in every run, all seven would have the two networks at the two highest peaks. It is not relabelled. To choose the label because the component is the strongest would be circular, since the rank of the peaks is what the claim tests, and its position does not favour that label. By the other label rule, map value, even the main run finds MidCC-Amy and not PCC-RSC-IC-Hpc.

The outcome also depends on the preparation. N1, with and without voxelwise detrending, and N2 without it find both networks with the two highest peaks, which would be partial. In N1 the time course of the main run's component resembles both networks (r 0.69 and 0.52), so it may be a blend. The variants find 7 to 10 labels, and only ACC, BG and LAPC are found in all six preparations. A distance limit of 1.0 mm leaves 7 labels in the main run.""")
rep(51,("It is not a robust result. The criterion is met in 4 of the 7 runs.","It is not a robust result. The criterion is met in 4 of the 7 runs, and these do not all use the same component. The main run and repeat 4 use the strong posterior one, and repeats 1 and 6 a weaker one. Which of them is the paper's network is what `fig2a-fifteen-networks` could not settle."))
s=src(54); k=s.index("**Proposed change: blocked.**")
setsrc(54,s[:k]+"""In the seven runs LAPC is found in only 4. All four meet at least the partial criterion, with Z 0.239 to 0.261 and P below 0.005, and one of them survives FDR. So 3 runs give partial, 1 gives reproduced, and 3 cannot read the pair. Where the pair cannot be read, the variants leave partial and reproduced as the possible outcomes, and never not reproduced. This is the steadiest of the correlations. Whether it survives FDR is unsettled.

**A proposal to block the claim was not accepted.** It was made because no single outcome has more than half of the seven runs. In the third round the verifier did not agree. Partial and reproduced are ordered, "partial or better" has 4 of 7, and the open question is which of the two it is, not whether the claim can be tested. Partial is the lower of the two and is what the main run gives. The outcome stays, marked as differing between runs, and the proposal is kept in the attempt record with this view added.""")
setsrc(60,"""**Result: blocked.** Four of the 7 runs do not find both networks, and the runs and variants that do find them disagree. The main run meets the criterion, with Z 0.139 and P 0.0403, within tolerance of 0.1296, and nothing else does. The two repeats that find both networks give negative means, -0.120 (P 0.086) and -0.146 (P 0.0495), which is not reproduced. The variants give P 0.53 and 0.34 in N1, which would be partial, and Z 0.280 in N2 without voxelwise detrending, above the tolerance. The outcome was reproduced until the third round, in which the verifier agreed with the change.

The change of sign follows the label. In repeats 3 and 6 the label PCC-RSC-IC-Hpc is on the weaker posterior component, and the strong one is called MidCC-Amy. The strong component's correlation with LAPC is positive in all four runs that find LAPC (0.139, 0.143, 0.154 and 0.161). So the claim is undecided because the posterior component cannot be identified (see `fig2a-fifteen-networks`), which speaks for blocked over both reproduced and not reproduced.""")
rep(94,("Three are judged and the others are blocked.","Two are judged and the others are blocked."))
s=src(94); a=s.index("**`fig3-cgcn-mgb-negative`: not reproduced.**"); b=s.index("**`figs23cd-seed-below-threshold`: blocked.**")
setsrc(94,s[:a]+"""**`fig3-cgcn-mgb-negative`: blocked.** Five of the seven runs find no MGB-Dien, and the variants disagree about its sign, so partial and not reproduced both stay possible in those five. Full reproduction is excluded, since CG-CN-LL has a positive mean under both readings in every run and variant that finds it. The evidence on MGB-Dien leans towards not reproduced and does not settle it. Its mean is positive under both readings in the main run (0.144 and 0.051), in repeat 6 (0.146 and 0.050) and in three variants. The only negative values come from N1, which has no normalization, -0.152 from a single pair and -0.007 over all 14, close to zero. The outcome was not reproduced, the main run's, until the third round, in which the verifier agreed with the change.

**`fig3-icsc-bghpclac-connectivity`: blocked.** Neither the main run nor any variant finds both IC-SC and BG-Hpc-LAC. Five of the six repeats do find both. The pair is then positive (Z 0.195 to 0.296, P 0.0006 to 0.014) and within tolerance of 0.2305 in all five. It survives FDR in three, which is reproduced, and not in two, which is partial. No outcome has more than half of the seven runs, but "partial or better" has 5, the argument that kept `fig3-acc-lapc-connectivity` from being blocked. Two things differ here. The main run, whose outcome is the one stated, cannot read the pair, and no variant can supply it. And where the pair is not read, not reproduced stays possible, while for ACC with LAPC the variants exclude it. No change was proposed for this claim, so none was reviewed, and it stays blocked. The repeats speak for the claim, and a new attempt could settle it. This is the clearest sign that the block is this attempt's and not the dataset's.

"""+s[b:])
R97=[("Partially reproduced (rests on an assumption) | ACC and PCC-RSC-IC-Hpc have the two highest peaks and 9 of 15 labels are found, but this holds in 2 of 7 runs. Proposed: not reproduced |","Not reproduced (rests on an assumption) | ACC and PCC-RSC-IC-Hpc have the two highest peaks in 2 of 7 runs; two midline components dominate in all 7, but the label of the posterior one changes |"),
("which is in 4 of 7 runs. Proposed: blocked |","which is in 4 of 7 runs. A proposal to block it was not accepted in round 3 |"),
("Reproduced (rests on an assumption) | Z 0.139, P 0.0403, in the main run only. Proposed: blocked |","Blocked: other | 4 of 7 runs do not find both networks; Z 0.139, P 0.0403 in the main run, negative in the two repeats that find both |"),
("Not reproduced (rests on an assumption) | Both networks have positive means, but MGB-Dien is found in 2 of 7 runs. Proposed: blocked |","Blocked: other | MGB-Dien is found in 2 of 7 runs, with positive means, and the variants disagree about its sign |")]
rep(97,*R97,
("Of 40 claims, 2 are reproduced, 12 are partially reproduced, 6 are not reproduced and 20 are blocked. A change of outcome is proposed for four of them and awaits a third round of verification. If all four were accepted, 1 would be reproduced, 10 partially reproduced, 6 not reproduced and 23 blocked.",
 "Of 40 claims, 1 is reproduced, 11 are partially reproduced, 6 are not reproduced and 22 are blocked. Three outcomes changed after the third round of verification, because most of the seven runs do not give what the main run gives. A fourth change, to block `fig3-acc-lapc-connectivity`, was proposed and not accepted."),
("The two reproduced claims rest on a posterior component that may blend two of the paper's networks.","The one reproduced claim rests on a posterior component that may blend two of the paper's networks."),
("For seven claims a network","For six of the claims judged a network"),
("The main run is one of the seven and has no special claim to be right.","The main run is one of the seven and has no special claim to be right. The outcomes are the main run's, except for the three changed after the third round, which are what most runs give."))
i,asc,nl=fmt[0]
open(P,'w').write(json.dumps(nb,indent=i,ensure_ascii=bool(asc))+nl)
P='entries/washington-2024/README.md'; s=open(P).read()
for a,b in R97+[("""Of 40 claims, 2 are reproduced, 12 are partially reproduced, 6 are not reproduced and
20 are blocked. A change is proposed for four of them (three to blocked, one to not reproduced) and awaits a
third round of verification.""","""Of 40 claims, 1 is reproduced, 11 are partially reproduced, 6 are not reproduced and
22 are blocked. Three outcomes changed after the third round of verification (two to blocked, one to not
reproduced). A proposal to block a fourth, `fig3-acc-lapc-connectivity`, was not accepted and stays on record."""),
("The outcomes above are those of the main run, and the notebook shows the other six beside it.","""The outcomes above are those of the main run, except for three where most runs give another one
(fig2a-fifteen-networks, fig3-pcc-rsc-lapc and fig3-cgcn-mgb-negative). The notebook shows all seven."""),
("""The posterior component on which both
  reproduced claims rest may blend PCC-RSC-IC-Hpc with MidCC-Amy. Seven claims use a network that only the
  variants find.""","""The posterior component on which the
  one reproduced claim rests may blend PCC-RSC-IC-Hpc with MidCC-Amy, and which label it gets changes between
  runs. Six of the claims judged use a network that the main run lacks and the variants find.""")]:
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
open(P,'w').write(s)
E
python3 $TMPDIR/nbedit.py && git diff --stat && grep -n "—\|rather" entries/washington-2024/README.md entries/washington-2024/*.ipynb | cut -c1-200
cat > $TMPDIR/syn.py <<'E'
import sys,json,numpy as np
sys.path.insert(0,'entries/washington-2024'); import batfmri as bf
from batfmri import *
src=''.join(json.load(open('entries/washington-2024/reproduce_washington_2024.ipynb'))['cells'][28]['source'])
a=src.index('from scipy.optimize'); b=src.index('print("\\nPeak Z of the three')
rng=np.random.default_rng(0); RUNS=[]
for k in range(4):
    xyz=np.stack(np.meshgrid(*[np.arange(-60,61,4)]*3,indexing='ij'),-1).reshape(-1,3); at=np.array([bf.EXPECTED_PEAKS[n][0] for n in NETWORKS],float)
    c=at+rng.normal(0,6,at.shape); m=np.exp(-((xyz[None]-c[:,None])**2).sum(-1)/200)*(5+rng.random((15,1))*5)
    g=dict(mean=m,xyz=xyz,rez=m.max(1)); g['labels']={'peak':assign_labels(m,xyz)}; RUNS.append(dict(name=f'r{k}',g=g))
has=lambda r,n: found(r["g"]["labels"]["peak"][n])
exec(src[a:b])
for r in RUNS:
    l=r['g']['labels']['peak']; p=posterior(r); assert abs(p[1]-l['PCC-RSC-IC-Hpc']['dist']/10)<1e-9 and p[3]>=-1e-9
    r['g']['rez']=np.eye(15)[l['PCC-RSC-IC-Hpc']['comp']]; assert abs(posterior(r)[3])<1e-9
print('ok')
E
executed/washington-2024/.venv/bin/python $TMPDIR/syn.py; date -u
```

```
schema_version: 1
name: washington-2024
type: reproduction
title: Resting-state networks of the pale spear-nosed bat (Washington et al. 2024)
description: Tests the findings of Washington et al. (2024) on OpenNeuro ds005233, which holds
  resting-state fMRI of eight of the paper's nine bats and ultrasonic noise runs of six. It rebuilds
  the study template from the T2 scans of 13 bats and repeats the group ICA with 15 components, the
  correlations between networks, the seed analysis and the noise block design. The region
  delineations, the echolocation runs, one resting-state run and the stimulus onsets are not in the
  dataset.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_washington_2024.ipynb
  title: Reproducing Washington et al. (2024) from OpenNeuro ds005233
  runtime_minutes: 28
helpers:
- batfmri.py
related:
- id: openneuro:ds005233/1.0.2
[... 18 more lines not kept]
```

**Agent**

The synthetic test passes, so the new print works. Next I'm writing the record, so the full run checks the final outcomes too.

**Agent calls Bash**

```bash
grep -n "proposed\|awaits\|third round" entries/washington-2024/README.md; python3 - <<'E'
import json
for i,c in enumerate(json.load(open('entries/washington-2024/reproduce_washington_2024.ipynb'))['cells']):
    for l in c['source']:
        if 'ropos' in l: print(i,l[:220])
E
cat > $TMPDIR/rec.py <<'E'
import yaml,copy
P='attempts/washington-2024-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def rep(o,a,b):
    assert o['notes'].count(a)==1,(o['claim'],a); o['notes']=o['notes'].replace(a,b)
MAINSTATED="The outcome stated is the main run's."
def dev(o,new):
    o['deviations']=copy.deepcopy(o['deviations']); n=0
    for i,x in enumerate(o['deviations']):
        if MAINSTATED in x: o['deviations'][i]=x.replace(MAINSTATED,new); n+=1
    assert n==1
RULE="The rule that an outcome must hold in more than half of the seven runs is this attempt's own. It was written before any of the six repeats was looked at, but after two earlier executions of the main analysis had been seen, and one trial repeat was printed after it was written."
NEW="The outcome stated is the one most of the seven runs give, not the main run's. "+RULE

o=O['fig2a-fifteen-networks']; assert o['proposed']['outcome']=='not_reproduced'
o['outcome']='not_reproduced'; del o['proposed']; dev(o,NEW)
rep(o,"ACC and PCC-RSC-IC-Hpc are found and have the two highest peaks of the 15 components, on the midline, in reversed order","The condition for a partial result, that ACC and PCC-RSC-IC-Hpc are found with the two highest peaks, holds in 2 of seven runs of the same route and fails in 5. The main run is one of the two. In it they have the two highest peaks of the 15 components, on the midline, in reversed order")
rep(o,"In five the label rule gives PCC-RSC-IC-Hpc to a weaker component.","In five the label rule gives PCC-RSC-IC-Hpc to a weaker component, with a peak of 4.15 to 6.55. What fails is therefore the identity of the posterior component, not the presence of two dominant midline components. In repeats 1 and 2 the strong one gets PCC-PPC-RAC or SC-CG-Hpc, neither counted as found, which follows from the least total distance over all labels. To relabel it because it is the strongest would be circular, since the rank of the peaks is what the claim tests. N1 in both forms and N2 without voxelwise detrending would give partial.")

o=O['fig3-acc-lapc-connectivity']
rep(o,"So 3 runs give partial, 1 reproduced and 3 blocked.","So 3 runs give partial, 1 reproduced and 3 blocked. Partial or better has 4 of 7, and partial is the lower of the two outcomes still possible. LAPC is found in only 4 of 7 runs, and whether the pair survives FDR is unsettled.")
o['proposed']['reason']+=" The rule was written before any of the six repeats was looked at, but after two earlier executions had been seen. The round 3 verifier did not agree and keeps partially_reproduced, still marked seed-sensitive. The main run meets the partial criterion, and 4 of 7 runs give partial or better. All five variants find both networks and meet it too. The three runs that cannot read the pair are blocked only because the variants split between partial and reproduced, and not reproduced is not among the possible outcomes in any of them. The rule treats partial and reproduced as unrelated outcomes, but they are ordered. The open question is partial or reproduced, not whether the claim can be tested. The author finds this argument sound and does not press the proposal."
o['proposed']['reason']=o['proposed']['reason'].replace("The rule, set before any repeat was seen, is that","The attempt's own rule is that")

o=O['fig3-pcc-rsc-lapc']; assert o['proposed']['outcome']=='blocked'
o['outcome']='blocked'; o['blocked_by']='other'; del o['proposed']; del o['assumed']; dev(o,NEW)
rep(o,"Mean Fisher Z 0.139","Four of seven runs of the same route do not find both networks, and the runs and variants that do find them disagree. In the main run mean Fisher Z is 0.139")
rep(o,"(95% half width 0.131), P = 0.0403, against","(95% half width 0.131) and P = 0.0403, against")
rep(o,"The criterion is met, with P just below the threshold.","The criterion is met there and nowhere else, with P just below the threshold.")
rep(o,"So 1 run gives reproduced, 2 not reproduced and 4 blocked.","So 1 run gives reproduced, 2 not reproduced and 4 blocked. The change of sign follows the label. In those two repeats PCC-RSC-IC-Hpc is the weaker posterior component and the strong one is called MidCC-Amy. The strong component's correlation with LAPC is positive in all four runs that find LAPC (0.139, 0.143, 0.154 and 0.161). The claim is undecided because the posterior component cannot be identified.")

o=O['fig3-cgcn-mgb-negative']; assert o['proposed']['outcome']=='blocked'
o['outcome']='blocked'; o['blocked_by']='other'; del o['proposed']; del o['assumed']; dev(o,NEW)
rep(o,"MGB-Dien is found, with a mean","Five of seven runs of the same route do not find MGB-Dien, and the variants disagree about its sign, so partial and not reproduced both stay possible. In the main run MGB-Dien is found, with a mean")
rep(o,"N1 alone has a negative mean for MGB-Dien, and judged by itself would be partial.","Full reproduction is excluded, since CG-CN-LL has a positive mean in every run and variant that finds it. N1 alone has a negative mean for MGB-Dien, -0.152 from a single pair and -0.007 over all 14, close to zero, and judged by itself would be partial. N1 has no normalization. The evidence leans towards not reproduced and does not settle it.")

o=O['fig3-acc-pcc-rsc-connectivity']
rep(o,"and 1 does not find PCC-RSC-IC-Hpc.","and 1 does not find PCC-RSC-IC-Hpc. The four do not all use the same component. The main run and repeat 4 use the strong posterior one, and repeats 1 and 6 the weaker one, the ambiguity on which fig2a-fifteen-networks fails.")
o=O['fig3-icsc-bghpclac-connectivity']
rep(o,"No outcome has more than half of the seven runs, so the claim stays blocked.","No outcome has more than half of the seven runs. Partial or better has 5, the argument that kept fig3-acc-lapc-connectivity from being blocked. Here the main run cannot read the pair, no variant can supply it, and not reproduced stays possible where it is not read, which the variants exclude for ACC with LAPC. No change was proposed or reviewed, so the claim stays blocked.")

V=d['verifications']; assert len(V)==2
R=[("fig2a-fifteen-networks",True,"not_reproduced",
"Partial needs ACC and PCC-RSC-IC-Hpc to be found with the two highest peaks. That holds in 2 of 7 runs and fails in 5 (cells 28, 29). In those five, the component labelled PCC-RSC-IC-Hpc peaks at 4.15 to 6.55. The dependence on labels is real, and the author discloses it. I would not relabel the strong component PCC-RSC-IC-Hpc. Doing so because it is the strongest would be circular, since peak rank is what the claim tests. Position does not favour it either. The record should state the limits of this outcome. What fails is the identity of the posterior component, not the presence of two dominant midline components. The variants N1 (both forms) and N2 without voxelwise detrending would give partial (cell 32). One gap. The position of the weaker component in each repeat is not printed, so I could not check how close those assignments were.",
"Changed from partially reproduced to not reproduced, and the proposal removed. The notes and the notebook now state the limits the verifier names. @GAP@"),
("fig3-acc-lapc-connectivity",False,"partially_reproduced",
"The main run meets the partial criterion, and 4 of 7 runs give partial or better (cells 28, 29, 53). The open question is partial or reproduced, not whether the claim can be tested. All five variants also find both networks and meet it. The three \"blocked\" runs are blocked only because the variants split between partial and reproduced (cells 29, 45). Not reproduced is not among the possible outcomes in any of them. The author's rule treats partial and reproduced as unrelated outcomes. They are ordered, and \"partial or better\" has the majority the rule asks for. Partial is the lower of the two outcomes still possible. The note should say that LAPC is found in only 4 of 7 runs and that FDR survival is unsettled.",
"Outcome kept as partially reproduced, marked seed-sensitive. The proposal stays on record with this view added to its reason, and the author does not press it. The notes now say that LAPC is found in only 4 of 7 runs and that FDR survival is unsettled. The same argument is now addressed for fig3-icsc-bghpclac-connectivity, which stays blocked, since its main run and variants never find both networks and not reproduced stays possible there."),
("fig3-pcc-rsc-lapc",True,"blocked",
"The criterion is met in the main run only (cells 28, 59). Four of 7 runs lack one of the networks, and the other two give negative means. The variants give partial, partial and not reproduced (cell 45). The reason should add that the sign change follows the label. In repeats 3 and 6, PCC-RSC-IC-Hpc is the weaker component and the strong one is called MidCC-Amy. The strong component's correlation with LAPC is positive in all four runs that find LAPC, 0.139, 0.143, 0.154 and 0.161 (cell 28). The claim is therefore undecided because the posterior component cannot be identified. My round 2 outcome of not reproduced applied to that execution alone (Z -0.0097).",
"Changed from reproduced to blocked (other), and the proposal removed. The mark for resting on an assumption is dropped, since a blocked outcome may not carry it. The notes and the notebook now say that the change of sign follows the label. The measured value kept is the main run's."),
("fig3-cgcn-mgb-negative",True,"blocked",
"MGB-Dien is found in 2 of 7 runs (cell 28). The variants disagree on its sign, so partial and not reproduced both stay possible in the other five (cells 29, 45, 95). Full reproduction is excluded. CG-CN-LL has a positive mean, under both readings, in every run and variant that finds it (cells 28, 95). The evidence leans towards not reproduced, but does not settle it. The only negative value comes from N1, which has no normalization, and over all pairs it is close to zero. The note should say so.",
"Changed from not reproduced to blocked (other), and the proposal removed. The mark for resting on an assumption is dropped, since a blocked outcome may not carry it. The notes and the notebook now say which way the evidence leans and where the negative value comes from.")]
V.append(dict(date='2026-12-26',kind='agent',by=V[0]['by'],
 reviewed="Round 3. The four proposed changes of outcome and the analysis behind them in the executed notebook. Nothing else was reviewed. The verifier read the code and did not run it. It agreed with three and disagreed with one. It asked that the record say what had been seen when the majority rule was set, which the deviations of the changed claims now do. It also asked for notes on two claims not under review, fig3-icsc-bghpclac-connectivity and fig3-acc-pcc-rsc-connectivity, which were added without a change of outcome. Its report is transcripts/washington-2024/verifier-3-report.md.",
 results=[dict(claim=c,agrees=a,outcome=o,reason=r,response=s) for c,a,o,r,s in R]))
# keep the field order used elsewhere, blocked_by after outcome
def order(o): 
    k=list(o); 
    if 'blocked_by' in k: k.remove('blocked_by'); k.insert(k.index('outcome')+1,'blocked_by')
    return {q:o[q] for q in k}
d['outcomes']=[order(o) for o in d['outcomes']]
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=112))
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']))
E
python3 $TMPDIR/rec.py && git diff --stat && python tools/entry.py check entries/washington-2024; git diff attempts | grep '^[-+]' | cut -c1-160 | head -150
```

```
8:22 are blocked. Three outcomes changed after the third round of verification (two to blocked, one to not
26 **How the seven runs are used.** This rule was written before any of the six repeats was looked at, but after two earlier executions of the main analysis had been seen, the one described by the earlier text and the one t
30 By the rule above the outcome of the main run is not what most runs give for four claims. These are `fig2a-fifteen-networks` (not reproduced in 5 of 7), `fig3-cgcn-mgb-negative` (blocked in 5 of 7), `fig3-pcc-rsc-lapc` (
30 **What the third round decided.** The verifier agreed with the first three, and they are changed. It did not agree with blocking `fig3-acc-lapc-connectivity`. The rule treats partial and reproduced as unrelated outcomes,
49 > The two midline networks proposed as the anterior and posterior nodes of the bat's default mode-like network, ACC and PCC-RSC-IC-Hpc, are positively correlated (Z = 0.3029, P = 0.01 uncorrected), a correlation that doe
54 **A proposal to block the claim was not accepted.** It was made because no single outcome has more than half of the seven runs. In the third round the verifier did not agree. Partial and reproduced are ordered, "partial 
94 **`fig3-icsc-bghpclac-connectivity`: blocked.** Neither the main run nor any variant finds both IC-SC and BG-Hpc-LAC. Five of the six repeats do find both. The pair is then positive (Z 0.195 to 0.296, P 0.0006 to 0.014) 
97 | `fig3-acc-lapc-connectivity` | Partially reproduced (rests on an assumption) | Z 0.248, P 0.0042, fails FDR; steady where LAPC is found, which is in 4 of 7 runs. A proposal to block it was not accepted in round 3 |

97 Of 40 claims, 1 is reproduced, 11 are partially reproduced, 6 are not reproduced and 22 are blocked. Three outcomes changed after the third round of verification, because most of the seven runs do not give what the main 
Counter({'blocked': 22, 'partially_reproduced': 11, 'not_reproduced': 6, 'reproduced': 1})
 attempts/was
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cp executed/washington-2024/reproduce_washington_2024.ipynb $TMPDIR/old.ipynb; python tools/entry.py all entries/washington-2024 > $TMPDIR/run.log 2>&1; echo exit $?; tail -15 $TMPDIR/run.log; date -u
cat > $TMPDIR/cmp.py <<'E'
import json,sys,os,re
t=os.environ['TMPDIR']
L=lambda p:[ ''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for c in json.load(open(p))['cells']]
a,b=L(t+'/old.ipynb'),L('executed/washington-2024/reproduce_washington_2024.ipynb')
import difflib
for i,(x,y) in enumerate(zip(a,b)):
    if x!=y:
        d=[l for l in difflib.unified_diff(x.splitlines(),y.splitlines(),lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
        print('cell',i,len(d)); print('\n'.join(q[:260] for q in d[:24]))
E
python3 $TMPDIR/cmp.py
```

```
Sat Dec 26 23:34:51 UTC 2026
exit 1
[32m    462[39m     [38;5;28;01mraise[39;00m [38;5;167;01mTimeoutError[39;00m()

[36mFile [39m[32m/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py:402[39m, in [36mFuture.__get_result[39m[34m(self)[39m
[32m    400[39m [38;5;28;01mif[39;00m [38;5;28mself[39m._exception [38;5;129;01mis[39;00m [38;5;129;01mnot[39;00m [38;5;28;01mNone[39;00m:
[32m    401[39m     [38;5;28;01mtry[39;00m:
[32m--> [39m[32m402[39m         [38;5;28;01mraise[39;00m [38;5;28mself[39m._exception
[32m    403[39m     [38;5;28;01mfinally[39;00m:
[32m    404[39m         [38;5;66;03m# Break a reference cycle with the exception in self._exception[39;00m
[32m    405[39m         [38;5;28mself[39m = [38;5;28;01mNone[39;00m

[31mBrokenProcessPool[39m: A process in the process pool was terminated abruptly while the future was running or pending.


0 error(s)
FAIL  reproduce_washington_2024.ipynb  (848 s)
Sat Dec 26 23:49:18 UTC 2026
```

**Agent**

The run failed after 14 minutes because a worker process was killed. It looks like memory, not my edit, so I'm checking where it stopped and how much memory is free.

**Agent calls Bash**

```bash
free -m; ps aux --sort=-rss | head -8 | cut -c1-150; python3 - <<'E'
import json,re
c=json.load(open('executed/washington-2024/reproduce_washington_2024.ipynb'))['cells']
for i,x in enumerate(c):
    if x['cell_type']=='code':
        for o in x.get('outputs',[]):
            if o['output_type']=='error': print('ERR cell',i,o['ename'],re.sub(r'\x1b\[[0-9;]*m','','\n'.join(o['traceback']))[:2500])
            t=''.join(o.get('text',''))
            for l in t.splitlines():
                if re.search(r'\bs\b.*(repeat|judged|GB|min)|repeat \d$|clock|\d+ s',l): print(i,l[:140])
E
grep -n "def clock" -A6 entries/washington-2024/*.ipynb | head; grep -rn "Killed\|earlyoom\|memory" .github/workflows/attempt.yml tools/*.sh | head; (dmesg 2>/dev/null | tail -5); grep -n "WORKERS" entries/washington-2024/*.ipynb | head -30 | cut -c1-180
```

```
total        used        free      shared  buff/cache   available
Mem:           15983        1029       14241          53        1110       14953
Swap:           3071           0        3071
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         7  0.0  0.0  17536  7644 ?        S    23:49   0:00 cut -c1-150
runner         6  0.0  0.0  17596  7496 ?        S    23:49   0:00 head -8
runner         2 50.0  0.0  10628  6408 ?        S    23:49   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/sna
runner         5  0.0  0.0   9964  4168 ?        R    23:49   0:00 ps aux --sort=-rss
1 ds005233 snapshot 1.0.2: 59 files, 5.99 GB
3 subjects with T2 scans: 13
6 volumes: 816 ; 100 blocks of 16 s at TR 2 s take 800 volumes; unexplained volumes: 16
7 Paper: FOV 30 x 30 x 18 mm, 32 slices, so 0.5625 mm slices
11 sform and qform of the functional runs (code 1 scanner, 2 aligned to another image), turn of the axes against the scanner's, and centre of t
13 [rest runs realigned: 38 s since the start]
16 T2 scans on the rebuilt template: correlation inside the head, after the affine and after the nonlinear step, and the bat's zoom along x, y 
16 template to the authors' space: r with the average mean EPI 0.625; median distance between the fits from 18 starts and the best 0.003 mm
16 [template and coregistration (N3): 149 s since the start]
17 [nonlinear registration to the mean EPI (N2): 389 s since the start]
17     run  r N1  r N2  r N3  r EPI-T2  spread of 7 starts (mm)  failed starts           shift N3           shift N2
17 front to back shifts of N3 (through the T2 scans) and N2 (EPI only) over the 14 runs: r 0.97
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/washington-2024 $TMPDIR; cmp executed/washington-2024/reproduce_washington_2024.ipynb $TMPDIR/old.ipynb && echo "executed copy still the old one"; sed 's/\x1b\[[0-9;]*m//g' $TMPDIR/run.log | cut -c1-200 | head -70; sed -n '/^def run/,/^def /p' tools/entry.py | head -150; grep -rn -i "oom\|memory" .github/workflows/*.yml tools/ --include=*.yml --include=*.sh --include=*.py | head
```

```
/tmp/claude-1001:
total 2864
drwx------  3 runner runner     4096 Dec 26 23:30 -home-runner-work--temp
drwx------  3 runner runner     4096 Dec 26 23:31 -home-runner-work-encore-registry-encore-registry
drwx-----T  7 runner runner     4096 Dec 26 23:49 .
drwxrwxrwt 17 nobody nogroup    4096 Dec 26 23:49 ..
drwxr-xr-x  2 runner runner       40 Dec 26 23:49 bash-edit-diff
-rw-r--r--  1 runner runner      513 Dec 26 23:49 cmp.py
-rw-r--r--  1 runner runner      432 Dec 26 23:31 dump.py
-rw-r--r--  1 runner runner    53896 Dec 26 23:31 nb.txt
-rw-r--r--  1 runner runner    14985 Dec 26 23:33 nbedit.py
-rw-r--r--  1 runner runner  2803368 Dec 26 23:34 old.ipynb
drwx------  2 runner runner     4096 Dec 26 23:30 plugin-tool-staging
-rw-r--r--  1 runner runner    11379 Dec 26 23:34 rec.py
-rw-r--r--  1 runner runner     3236 Dec 26 23:49 run.log
-rw-r--r--  1 runner runner     1049 Dec 26 23:33 syn.py
drwx------  2 runner runner     4096 Dec 26 23:35 tmp698c4h2f_kernels

executed/washington-2024:
total 2760
[... 114 more lines not kept]
```

**Agent**

The failure came during the repeats, before the cell I changed, so my edit isn't the cause. I'm looking at how much memory that step holds before running it again.

**Agent calls Bash**

```bash
cd entries/washington-2024; python3 - <<'E'
import json
c=json.load(open('reproduce_washington_2024.ipynb'))['cells']
for i in (1,13,19,25): print('=====',i); print(''.join(c[i]['source']))
E
grep -n "^def normalized_series" -A32 batfmri.py; grep -n "_SERIES" batfmri.py; grep -n "^def reduce_subject\|^def detrend_voxels\|^def group_ica\|^def gift_mask" -A22 batfmri.py | head -110
python3 - <<'E'
import json
c=json.load(open('../../executed/washington-2024/reproduce_washington_2024.ipynb'))['cells']
for i in (3,19): print(''.join(''.join(o.get('text','')) for o in c[i]['outputs'])[:2500])
E
```

```
===== 1
import os
import re
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

# Hold the arithmetic to one instruction set (AVX2), before numpy is imported, so that every x86-64 machine rounds alike.
# The registration below turns differences in the last digit into different networks.
os.environ.update({"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "OPENBLAS_CORETYPE": "Haswell",
                   "NPY_DISABLE_CPU_FEATURES": "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"})

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.ndimage import maximum_filter

import batfmri as bf
from batfmri import AFF, NETWORKS, NOISE_BATS, REST_BATS, SHAPE, found, pair, seed_for
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u
cat > $TMPDIR/mem.sh <<'E'
while [ ! -e $TMPDIR/stopmem ]; do
 echo "$(date -u +%T) avail $(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo) swapfree $(awk '/SwapFree/{print int($2/1024)}' /proc/meminfo) rss $(ps -eo rss=,comm= --sort=-rss | head -6 | awk '{printf "%d:%s ",$1/1024,$2}')" >> $TMPDIR/mem.log; sleep 3; done
E
rm -f $TMPDIR/stopmem $TMPDIR/mem.log; bash $TMPDIR/mem.sh & M=$!
python tools/entry.py all entries/washington-2024 > $TMPDIR/run2.log 2>&1; echo exit $?
touch $TMPDIR/stopmem; wait $M; tail -3 $TMPDIR/run2.log | cut -c1-300; date -u
echo "lowest available memory:"; sort -t' ' -k3 -n $TMPDIR/mem.log | head -4; tail -3 $TMPDIR/mem.log
python3 $TMPDIR/cmp.py
```

```
Sat Dec 26 23:49:54 UTC 2026
exit 0
Installed kernelspec registry-washington-2024 in executed/washington-2024/.venv/share/jupyter/kernels/registry-washington-2024
0 error(s)
pass  reproduce_washington_2024.ipynb  (2247 s)
Sun Dec 27 00:27:49 UTC 2026
lowest available memory:
00:03:39 avail 2007 swapfree 2620 rss 9003:python 8889:python 5130:python 72:jupyter-nbconve 57:python 7:head 
00:03:35 avail 2044 swapfree 3011 rss 8833:python 8625:python 5131:python 375:python 72:jupyter-nbconve 7:head 
00:03:42 avail 2086 swapfree 2218 rss 8919:python 8775:python 4796:python 23:jupyter-nbconve 15:python 7:head 
00:04:27 avail 2996 swapfree 1748 rss 8106:python 7939:python 4358:python 22:jupyter-nbconve 15:python 3:ps 
00:27:40 avail 13442 swapfree 2369 rss 31:jupyter-nbconve 15:python 7:head 3:awk 3:ps 3:bash 
00:27:43 avail 14700 swapfree 2584 rss 80:python 6:head 3:awk 3:ps 3:bash 3:bash 
00:27:46 avail 14710 swapfree 2584 rss 187:python 7:head 3:awk 3:ps 3:bash 3:bash 
cell 13 2
-[rest runs realigned: 38 s since the start]
+[rest runs realigned: 51 s since the start]
cell 16 2
-[template and coregistration (N3): 149 s since the start]
+[template and coregistration (N3): 188 s since the start]
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^def first_level" -A75 entries/washington-2024/batfmri.py; grep -n "^def load_nifti\|^def _get" -A22 entries/washington-2024/batfmri.py; date -u
```

```
744:def first_level(url, brain, first_onsets=(0.0, 16.0, 32.0), n_vols=816):
745-    """Stream one noise run, smooth it, and fit the block model with SPM12's default high-pass filter and a
746-    pooled AR(1). Returns contrast, variance and block averages at every brain voxel."""
747-    box = bounding_box(brain, pad=0)
748-    br = brain[box]
749-    y = np.zeros((int(brain.sum()), n_vols - N_DROP), "f4")
750-    head, zero = [], 0
751-    for i, v in noise_chunks(url, n_vols):
752-        for j in range(v.shape[-1]):
753-            t = i + j
754-            if t < N_DROP:
755-                continue
756-            y[:, t - N_DROP] = gaussian_filter(v[..., j][box].astype("f4"), FWHM / 2.3548 / 2)[br]
757-    base = y.mean(1)
758-    ok = base > 0.1 * np.median(base)
759-    y = 100 * y / np.maximum(base, 1e-3)[:, None]                                    # percent of the voxel's mean
760-    y[~ok] = 0
761-    n = y.shape[1]
762-    out = {"ok": ok, "base": base}
763-    for f0 in first_onsets:
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/washington-2024; grep -n "^def _lambda" -A16 batfmri.py; grep -n "_lambda(" batfmri.py *.ipynb | cut -c1-160
cat > $TMPDIR/lam.py <<'E'
import sys,resource,time,os
sys.path.insert(0,'.'); import numpy as np, batfmri as bf
which=sys.argv[1]; m=np.zeros(bf.SHAPE,bool); rng=np.random.default_rng(1); m[8:-8,12:-12,10:-10]=True
ok=rng.random(m.sum())>.02
r=rng.standard_normal((int(ok.sum()),400)); mask=bf._unmask(ok,m)
b=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6; t=time.time()
v=bf._lambda(r,mask)
print(int(ok.sum()),'x 400 voxels; peak before',round(b,2),'after',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),'GB',round(time.time()-t,1),'s',np.array(v).tolist())
E
../../executed/washington-2024/.venv/bin/python $TMPDIR/lam.py x
```

```
818:def _lambda(r, mask):
819-    """Roughness (sum of squared first differences of unit-norm residuals), per axis, mean over voxels."""
820-    return [_lam_axis(r, mask, ax) for ax in range(3)]
821-
822-
823-def _lam_axis(r, mask, ax):
824-    ids = np.full(mask.shape, -1)
825-    ids[mask] = np.arange(len(r))
826-    a, b = np.moveaxis(ids, ax, 0)[:-1].ravel(), np.moveaxis(ids, ax, 0)[1:].ravel()
827-    k = (a >= 0) & (b >= 0)
828-    return float(np.mean([((r[b[k][i::9]] - r[a[k][i::9]]) ** 2).sum(1).mean() for i in range(9)]))
829-
830-
831-def fwhm_from_lambda(lam):
832-    return np.sqrt(4 * np.log(2) / np.asarray(lam))        # voxels
833-
834-
batfmri.py:778:                       smooth=_lambda(res[ok] / np.sqrt(np.maximum(s2[ok], 1e-12) * df)[:, None], _unmask(ok, brain)))
batfmri.py:818:def _lambda(r, mask):
batfmri.py:831:def fwhm_from_lambda(lam):
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cp batfmri.py $TMPDIR/batfmri_old.py
python3 - <<'E'
p='batfmri.py'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("""        rho = float((res[ok, 1:] * res[ok, :-1]).sum() / (res[ok] ** 2).sum())
""","""        rho = float((res[ok, 1:] * res[ok, :-1]).sum() / (res[ok] ** 2).sum())
        del res                                       # arrays of voxels x time are freed as soon as they are used
""")
r("""        res = yw - b @ dw.T
        df = n""","""        res = yw - b @ dw.T
        del yw
        df = n""")
r("""        if f0 == first_onsets[0]:
            del yw, res
""","""        del res
        if f0 == first_onsets[0]:
""")
r("""            out["avg"], out["n_blocks_avg"] = avg / len(on), len(on)
    return out""","""            out["avg"], out["n_blocks_avg"] = avg / len(on), len(on)
            del tc
    return out""")
open(p,'w').write(s)
E
git diff batfmri.py
cat > $TMPDIR/fl.py <<'E'
import sys,os,resource,time,importlib.util,pickle
os.environ.update({"OMP_NUM_THREADS":"1","OPENBLAS_NUM_THREADS":"1","OPENBLAS_CORETYPE":"Haswell"})
import numpy as np
sp=importlib.util.spec_from_file_location('bf',sys.argv[1]); bf=importlib.util.module_from_spec(sp); sp.loader.exec_module(bf)
brain=np.zeros(bf.SHAPE,bool); brain[18:-18,20:-20,18:-18]=True      # about half the brain's voxels
def chunks(url,n,step=68):
    r=np.random.default_rng(3); base=r.integers(400,1200,bf.SHAPE)
    for i in range(0,n,step):
        j=min(i+step,n); yield i,(base[...,None]+r.integers(-40,40,bf.SHAPE+(j-i,),dtype='i2')).astype('i2')
bf.noise_chunks=chunks; t=time.time(); out=bf.first_level('x',brain)
pickle.dump(out,open(sys.argv[2],'wb')); print(sys.argv[2][-7:],int(brain.sum()),'voxels, peak GB',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),round(time.time()-t),'s')
E
PY=../../executed/washington-2024/.venv/bin/python
$PY $TMPDIR/fl.py $TMPDIR/batfmri_old.py $TMPDIR/old.pkl & $PY $TMPDIR/fl.py batfmri.py $TMPDIR/new.pkl & wait
$PY - <<'E'
import pickle,os,numpy as np
a,b=(pickle.load(open(f"{os.environ['TMPDIR']}/{n}.pkl",'rb')) for n in ('old','new'))
def eq(x,y): return all(eq(x[k],y[k]) for k in x) and x.keys()==y.keys() if isinstance(x,dict) else np.array_equal(x,y)
print('bit-identical:',eq(a,b))
E
```

```
diff --git a/entries/washington-2024/batfmri.py b/entries/washington-2024/batfmri.py
index 2b28e7ca..9e4148e0 100644
--- a/entries/washington-2024/batfmri.py
+++ b/entries/washington-2024/batfmri.py
@@ -766,18 +766,20 @@ def first_level(url, brain, first_onsets=(0.0, 16.0, 32.0), n_vols=816):
         pin = np.linalg.pinv(d)
         res = y - (y @ pin.T) @ d.T
         rho = float((res[ok, 1:] * res[ok, :-1]).sum() / (res[ok] ** 2).sum())
+        del res                                       # arrays of voxels x time are freed as soon as they are used
         wh = lambda a: np.concatenate([a[..., :1] * np.sqrt(1 - rho ** 2), a[..., 1:] - rho * a[..., :-1]], -1)
         dw = wh(d.T).T
         yw = wh(y)
         pin = np.linalg.pinv(dw)
         b = yw @ pin.T
         res = yw - b @ dw.T
+        del yw
         df = n - np.linalg.matrix_rank(dw)
         s2 = (res ** 2).sum(1) / df
         out[f0] = dict(con=b[:, 0], s2=s2, c=float((pin @ pin.T)[0, 0]), df=df, rho=rho,
                        smooth=_lambda(res[ok] / np.sqrt(np.maximum(s2[ok], 1e-12) * df)[:, None], _unmask(ok, brain)))
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import json,os
P='entries/washington-2024/reproduce_washington_2024.ipynb'
raw=open(P).read(); nb=json.loads(raw)
f=[(i,a,n) for i in (1,2,None) for a in (0,1) for n in ('','\n') if json.dumps(nb,indent=i,ensure_ascii=bool(a))+n==raw][0]
c=nb['cells'][33]; s=''.join(c['source'])
a="The `repeats` output gives the place of the component labelled PCC-RSC-IC-Hpc in each run, and how much total distance it would add to give that label to the strong one."
assert s.count(a)==1
s=s.replace(a,"In those four the weaker component lies 0.73 to 0.97 mm from the paper's position for PCC-RSC-IC-Hpc, nearer than the strong one.\n\n**Two of the five labels are close to a tie.** To give the label to the strong component would add 0.61, 1.64 and 1.25 mm to the total distance of the 15 labels in repeats 1, 3 and 6, but only 0.11 mm in repeats 2 and 5 (`repeats` output). If both of those went the other way, 4 of the 7 runs would give partial and the outcome would be partially reproduced. The rule is applied as it was written, and the outcome rests on it. This table was added after the third round, in answer to the verifier, who had noted that it was missing.")
c['source']=s.splitlines(True)
s=''.join(nb['cells'][97]['source']); a="but the label of the posterior one changes |"; assert s.count(a)==1
nb['cells'][97]['source']=s.replace(a,"but the label of the posterior one changes, and is close to a tie in two runs |").splitlines(True)
open(P,'w').write(json.dumps(nb,indent=f[0],ensure_ascii=bool(f[1]))+f[2])
P='entries/washington-2024/README.md'; s=open(P).read()
for x,y in ((a,"but the label of the posterior one changes, and is close to a tie in two runs |"),("It takes about 28 minutes, most of it","It takes 30 to 40 minutes, most of it")):
    assert s.count(x)==1,x; s=s.replace(x,y)
open(P,'w').write(s)
P='entries/washington-2024/entry.yaml'; s=open(P).read(); assert 'runtime_minutes: 28' in s; open(P,'w').write(s.replace('runtime_minutes: 28','runtime_minutes: 37'))
P='attempts/washington-2024-01.yaml'
import yaml
d=yaml.safe_load(open(P)); o=d['outcomes'][0]; x="N1 in both forms and N2 without voxelwise detrending would give partial."
assert o['notes'].count(x)==1
o['notes']=o['notes'].replace(x,"Where the weaker component counts as found it lies 0.73 to 0.97 mm from the paper's position. To give the label to the strong one would add 0.61, 1.64 and 1.25 mm to the total distance of the 15 labels in repeats 1, 3 and 6, but only 0.11 mm in repeats 2 and 5. If both of those went the other way, 4 of 7 runs would give partial, so the outcome rests on the label rule. "+x)
r=d['verifications'][2]['results'][0]; assert '@GAP@' in r['response']
r['response']=r['response'].replace('@GAP@',"The place of the component labelled PCC-RSC-IC-Hpc is now printed for every run, with the total distance added if the strong component had the label. The weaker one lies 0.73 to 0.97 mm from the paper's position in the four repeats where it counts as found. The label is clear in repeats 1, 3 and 6 (0.61, 1.64 and 1.25 mm added) and close to a tie in repeats 2 and 5 (0.11 mm each). If both went the other way, 4 of 7 runs would give partial. The verifier had not seen these numbers when it agreed. The rule is applied as written, the outcome follows it, and the text says how close it is.")
d['verifications'][2]['reviewed']+=" After the round the entry was re-run in full with this table added. The helper now frees memory earlier in the noise fit, after one run was stopped there, and this changes no number."
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=112))
E
python tools/entry.py check entries/washington-2024 || exit 1
date -u; rm -f $TMPDIR/stopmem $TMPDIR/mem.log; bash $TMPDIR/mem.sh & M=$!
python tools/entry.py all entries/washington-2024 > $TMPDIR/run3.log 2>&1; echo exit $?
touch $TMPDIR/stopmem; wait $M; tail -3 $TMPDIR/run3.log | cut -c1-300; date -u
echo "lowest available memory:"; sort -t' ' -k3 -n $TMPDIR/mem.log | head -3
python3 $TMPDIR/cmp.py | grep -v "since the start\]"
```

```
0 error(s)
Sun Dec 27 00:29:19 UTC 2026
exit 0
Installed kernelspec registry-washington-2024 in executed/washington-2024/.venv/share/jupyter/kernels/registry-washington-2024
0 error(s)
pass  reproduce_washington_2024.ipynb  (2228 s)
Sun Dec 27 01:06:45 UTC 2026
lowest available memory:
00:50:29 avail 4370 swapfree 2948 rss 6438:python 6247:python 6247:python 6247:python 6247:python 375:python 
00:57:05 avail 4401 swapfree 2949 rss 6484:python 6365:python 6318:python 6318:python 6318:python 375:python 
00:50:32 avail 4428 swapfree 2948 rss 6438:python 6247:python 6247:python 6247:python 6247:python 375:python 
cell 13 2
cell 16 2
cell 17 2
cell 19 8
cell 25 2
cell 27 14
cell 28 9
+
+The component labelled PCC-RSC-IC-Hpc in each run (? not found): peak, distance from the paper's PCC-RSC-IC-Hpc and MidCC-Amy (mm), and the total distance added if the highest component of the run had this label (mm, 0 where it has):
[... 10 more lines not kept]
```

**Agent**

The final run passes, memory now has twice the headroom, and all numbers match. Last checks: that only the intended outcomes changed, the writing rules, and which files I touched.

**Agent calls Bash**

```bash
python tools/entry.py check entries/washington-2024; git status --short | grep -v '^??'
python3 - <<'E'
import yaml,subprocess,json
P='attempts/washington-2024-01.yaml'
a=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+P])); b=yaml.safe_load(open(P))
for x,y in zip(a['outcomes'],b['outcomes']):
    k=[q for q in {**x,**y} if x.get(q)!=y.get(q)]
    if k: print(x['claim'],x['outcome'],'->',y['outcome'],y.get('blocked_by',''),k)
print('other fields same:',all(a[k]==b[k] for k in a if k not in('outcomes','verifications')),a['verifications']==b['verifications'][:2],[(r['claim'],r['agrees'],r['outcome']) for r in b['verifications'][2]['results']])
E
git diff | grep '^+' | grep -n "—\|–\|\brather\b\|@GAP" ; python tools/agent_run.py proposals author-revise-3 washington-2024; date -u
```

```
0 error(s)
 M attempts/washington-2024-01.yaml
 M entries/washington-2024/README.md
 M entries/washington-2024/batfmri.py
 M entries/washington-2024/entry.yaml
 M entries/washington-2024/reproduce_washington_2024.ipynb
fig2a-fifteen-networks partially_reproduced -> not_reproduced  ['outcome', 'notes', 'proposed', 'deviations']
fig3-acc-pcc-rsc-connectivity reproduced -> reproduced  ['notes']
fig3-acc-lapc-connectivity partially_reproduced -> partially_reproduced  ['notes', 'proposed']
fig3-pcc-rsc-lapc reproduced -> blocked other ['outcome', 'assumed', 'notes', 'proposed', 'deviations', 'blocked_by']
fig3-icsc-bghpclac-connectivity blocked -> blocked other ['notes']
fig3-cgcn-mgb-negative not_reproduced -> blocked other ['outcome', 'assumed', 'notes', 'proposed', 'deviations', 'blocked_by']
other fields same: True True [('fig2a-fifteen-networks', True, 'not_reproduced'), ('fig3-acc-lapc-connectivity', False, 'partially_reproduced'), ('fig3-pcc-rsc-lapc', True, 'blocked'), ('fig3-cgcn-mgb-negative', True, 'blocked')]
true
Sun Dec 27 01:07:08 UTC 2026
```

**Agent**

Round 3 is recorded: three outcomes changed and one proposal stands. The final full run passed in 37 minutes with 0 errors, and every earlier result matches the previous run. Nothing was committed or pushed.

## Outcomes that changed (verifier agreed)

| Claim | Before | Now |
|---|---|---|
| `fig2a-fifteen-networks` | partially reproduced | not reproduced |
| `fig3-pcc-rsc-lapc` | reproduced | blocked (other) |
| `fig3-cgcn-mgb-negative` | not reproduced | blocked (other) |

The two newly blocked claims no longer carry `assumed`, because the schema does not allow it on a blocked outcome. The tally is now 1 reproduced, 11 partially reproduced, 6 not reproduced and 22 blocked.

## Proposal that stands (verifier disagreed)
`fig3-acc-lapc-connectivity` stays partially reproduced. The proposal to block it remains in the record with the verifier's view added: 4 of 7 runs give partial or better, so the claim can be tested. I find that argument sound and say so there.

## `fig2a-fifteen-networks` is a close call
The verifier noted that the position of the weaker posterior component was not printed for each repeat, so I added that table. It shows that the label is close to a tie in repeats 2 and 5, at 0.11 mm of total distance. If both went the other way, 4 of 7 runs would give partial, and so would the outcome under the majority rule. The verifier had not seen these numbers when it agreed. I applied the rule as written, and the notebook, record and README all say how close it is.

## Other changes
- **Notes on two claims not under review:** at the verifier's request, I added notes to `fig3-icsc-bghpclac-connectivity` and `fig3-acc-pcc-rsc-connectivity`. Their outcomes are unchanged.
- **The majority rule:** the record now says it is this attempt's own, and that two earlier executions had been seen when it was written.
- **Memory fix:** my first run this session failed when a worker process was killed, most likely for lack of memory in the noise fit. `batfmri.py` now frees large arrays earlier there. Its results were bit-identical on synthetic data, and the lowest free memory rose from 2.0 to 4.4 GB.
- **Runtime:** the README and `entry.yaml` now give the longer time, 30 to 40 minutes and 37 minutes.

## End of run

35 turns, 96 minutes, $3.02 at API prices, result: success.
