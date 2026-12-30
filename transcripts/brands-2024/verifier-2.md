# brands-2024 · verifier-2 · run 52661488707

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; cat round-1-report.md; wc -c $(find . -type f) | tail -40
```

```
.:
total 720
drwxr-xr-x 6 runner runner    4096 Dec 30 03:25 .
drwxr-xr-x 8 runner runner    4096 Dec 30 03:25 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:16 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:16 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 30 03:25 .claude
-rw-r--r-- 1 runner runner       0 Dec 30 03:25 .env
-rw-r--r-- 1 runner runner       0 Dec 30 03:25 .env.development
-rw-r--r-- 1 runner runner       0 Dec 30 03:25 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 30 03:25 .env.local
-rw-r--r-- 1 runner runner       0 Dec 30 03:25 .env.production
-rw-r--r-- 1 runner runner       0 Dec 30 03:25 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 30 03:25 .env.test
-rw-r--r-- 1 runner runner       0 Dec 30 03:25 .env.test.local
drwx------ 2 runner runner    4096 Dec 30 03:25 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:16 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:16 .github
-rw-r--r-- 1 runner runner       0 Dec 30 03:25 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 02:16 .idea
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; cat brands-2024-01.yaml | head -c 40000
```

```
<persisted-output>
Output too large (44.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/1f329f1a-a7b3-4a61-a5ac-235123261260/tool-results/bsdksksk7.txt

Preview (first 2KB):
# Brands et al. (2024) from OPENNEURO:ds004194

Tests the findings of [Brands et al. (2024)](https://doi.org/10.1371/journal.pcbi.1012161), "Temporal dynamics of short-term neural adaptation across human visual cortex", on snapshot 3.0.0 of [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0). The dataset holds the paper's intracranial recordings of four patients (sub-p11 to sub-p14) who saw single and repeated images of six categories, with the authors' broadband signal, electrode lists and model fits.

All 30 claims were tested: 25 are reproduced, 4 partially reproduced and 1 not reproduced.

| Claim | Outcome | Rests on an assumption | Depends on the seed |
|---|---|---|---|
| 79 visually responsive electrodes (17, 15, 47) | Reproduced |  |  |
| 26, 12 and 6 category-selective electrodes | Partially reproduced | yes |  |
| Category scaling improves the DN model | Reproduced |  |  |
| DN model better than L+Q and A+S | Partially reproduced |  |  |
| Sustained response lowest in V1-V3 | Reproduced |  |  |
| Slower rise in higher areas | Reproduced |  |  |
| Wider transient in higher areas | Reproduced | yes |  |
| The broadening grows with duration | Reproduced |  |  |
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +40001 brands-2024-01.yaml
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/1f329f1a-a7b3-4a61-a5ac-235123261260/tool-results/blv3hxtmc.txt

Preview (first 2KB):
00). It is larger
    at 1 than at 0.5 in both (reading (a)). In the data it does not rise at each step (reading (b)), as
    in the figures. All readings and seeds agree. The highest threshold has six electrodes from three
    patients. The Methods' rule leaves one electrode there, so this claim is judged on the authors' lists
    only. At 0.75 that rule gives 8 electrodes and a difference of 40.7 points.
  deviations:
  - The electrodes are those of the authors' lists. The Methods' rule leaves one electrode at a threshold
    of 1 and cannot be judged there.
  - The first response is the plain mean of the conditions available at each sample (reading (a) of (S));
    the code's running average (b) was run beside it. The 300-sample window for the area is from the code
    (time_window.txt), as the Methods give none.
  - The Methods do not say what the residual of the fit is. Both readings were run, the errors at all
    samples and the code's summed squared error with the shift truncated to whole samples.
- claim: fig9-lingering-normalization-preferred
  outcome: reproduced
  notebook: reproduce_brands_2024.ipynb
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat brands-2024.yaml
```

```
<persisted-output>
Output too large (50.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/1f329f1a-a7b3-4a61-a5ac-235123261260/tool-results/bpdwf66k6.txt

Preview (first 2KB):
# Claims for Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human
# visual cortex", PLOS Computational Biology, doi:10.1371/journal.pcbi.1012161, tested on
# OPENNEURO:ds004194.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, paper/10.1371-journal.pcbi.1012161.txt (PubMed Central
# PMC11166327, JATS flattened), with main text, Methods and all supplement legends. Of the supplement
# PDFs, S1, S2, S4, S5, S7 and S8 Figs and S1 to S4 Tables were opened; S3, S6, S9, S10 and S11 Figs
# were read from their legends only, and
# the three files after S4 Table (s016 to s018) are the published review correspondence. The authors' replies in
# it (cited as "review reply") are used only where they explain a method; no claim comes from them.
# Figures 3 to 9 were opened at the publisher. Equation 1 and the Data
# Availability statement were read in the JATS XML (Europe PMC). The text prints no value of any
# summary metric and no exact p-value. Values quoted below "from the figure" were read by eye and are
# context for the reader, not targets, except where a claim lists them under expected.
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/o; cat > $TMPDIR/d.py <<'E'
import json,sys
for f in ['reproduce_brands_2024','cross_validation']:
    nb=json.load(open(f+'.ipynb')); out=open(sys.argv[1]+'/'+f+'.txt','w')
    for i,c in enumerate(nb['cells']):
        out.write(f"\n##### [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            out.write('--- OUT '+o['output_type']+'\n'+t+'\n')
E
python3 $TMPDIR/d.py $TMPDIR/o; wc $TMPDIR/o/*; echo $TMPDIR
```

```
339   5003  31243 /tmp/claude-1001/o/cross_validation.txt
  2834  34491 233540 /tmp/claude-1001/o/reproduce_brands_2024.txt
  3173  39494 264783 total
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Brands et al. (2024) from OPENNEURO:ds004194
2	
3	Tests the findings of [Brands et al. (2024)](https://doi.org/10.1371/journal.pcbi.1012161), "Temporal dynamics of short-term neural adaptation across human visual cortex", on snapshot 3.0.0 of [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0). The dataset holds the paper's intracranial recordings of four patients (sub-p11 to sub-p14) who saw single and repeated images of six categories, with the authors' broadband signal, electrode lists and model fits.
4	
5	All 30 claims were tested: 25 are reproduced, 4 partially reproduced and 1 not reproduced.
6	
7	| Claim | Outcome | Rests on an assumption | Depends on the seed |
8	|---|---|---|---|
9	| 79 visually responsive electrodes (17, 15, 47) | Reproduced |  |  |
10	| 26, 12 and 6 category-selective electrodes | Partially reproduced | yes |  |
11	| Category scaling improves the DN model | Reproduced |  |  |
12	| DN model better than L+Q and A+S | Partially reproduced |  |  |
13	| Sustained response lowest in V1-V3 | Reproduced |  |  |
14	| Slower rise in higher areas | Reproduced |  |  |
15	| Wider transient in higher areas | Reproduced | yes |  |
16	| The broadening grows with duration | Reproduced |  |  |
17	| LOTC more sustained than VOTC | Reproduced |  | yes |
18	| DN model predicts the response shapes | Reproduced |  |  |
19	| Same area differences for preferred and non-preferred images | Reproduced |  |  |
20	| Repetition suppression that recovers with the interval, in all areas | Reproduced |  |  |
[... 50 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "brands-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: brands-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds004194
6	  version: 3.0.0
7	  doi: 10.18112/openneuro.ds004194.v3.0.0
8	  relation: primary
9	paper: doi:10.1371/journal.pcbi.1012161
10	date: 2026-12-29
11	entry: brands-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 999 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "brands-2024.yaml"
}
```

```
1	# Claims for Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human
2	# visual cortex", PLOS Computational Biology, doi:10.1371/journal.pcbi.1012161, tested on
3	# OPENNEURO:ds004194.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record, paper/10.1371-journal.pcbi.1012161.txt (PubMed Central
8	# PMC11166327, JATS flattened), with main text, Methods and all supplement legends. Of the supplement
9	# PDFs, S1, S2, S4, S5, S7 and S8 Figs and S1 to S4 Tables were opened; S3, S6, S9, S10 and S11 Figs
10	# were read from their legends only, and
11	# the three files after S4 Table (s016 to s018) are the published review correspondence. The authors' replies in
12	# it (cited as "review reply") are used only where they explain a method; no claim comes from them.
13	# Figures 3 to 9 were opened at the publisher. Equation 1 and the Data
14	# Availability statement were read in the JATS XML (Europe PMC). The text prints no value of any
15	# summary metric and no exact p-value. Values quoted below "from the figure" were read by eye and are
16	# context for the reader, not targets, except where a claim lists them under expected.
17	#
18	# Seen of the dataset: its title and its archive description (README, first part), which says that sub-p11 to
19	# sub-p14 saw the color images and that processed data and model fits of this paper are among its
20	# derivatives. No file listing, file or data was opened.
[... 720 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/reproduce_brands_2024.txt",
 "allow_large": true
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Brands et al. (2024) from OPENNEURO:ds004194
4	
5	Paper: Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human visual cortex", PLOS Computational Biology, [doi:10.1371/journal.pcbi.1012161](https://doi.org/10.1371/journal.pcbi.1012161).
6	
7	Dataset: [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0), snapshot 3.0.0, doi:10.18112/openneuro.ds004194.v3.0.0. The paper cites no version. The Brands et al. derivatives first appear in snapshot 2.0.0 (2024-05-03), and 3.0.0 (2025-04-01) is the most recent published one, so it is pinned. Every file is read through the address of this snapshot, and its `id` is printed at the end.
8	
9	The claims file (`claims/brands-2024.yaml`) was written from the version of record with its Methods, supplement legends and tables, and the paper's code. Letters in parentheses, such as (V) or (T), are the shared methods of its header. Main results use the Methods; choices that only the code makes are variants, and are labelled so.
10	
11	Two claims need cross-validated fits, which take most of the computing time. They are in `cross_validation.ipynb`; all others are here. None is blocked.
12	
13	| Claim | Where in the paper | |
14	|---|---|---|
15	| `electrodes-visually-responsive` | Methods, Data summary | tested here |
16	| `electrodes-category-selective` | Methods, Data summary | tested here |
17	| `fig3c-category-scaling` | Figure 3C | tested in the other notebook |
18	| `s1a-dn-against-two-channel` | S1A Fig | tested in the other notebook |
19	| `fig4a-transient-sustained` | Figure 4A | tested here |
20	| `fig4b-time-to-peak` | Figure 4B, circle markers | tested here |
[... 2815 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/cross_validation.txt"
}
```

```
1	
2	##### [0] markdown
3	# Brands et al. (2024): cross-validated model comparison
4	
5	Paper: Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human visual cortex", PLOS Computational Biology, [doi:10.1371/journal.pcbi.1012161](https://doi.org/10.1371/journal.pcbi.1012161).
6	
7	Dataset: [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0), snapshot 3.0.0, doi:10.18112/openneuro.ds004194.v3.0.0. The paper cites no version. The Brands et al. derivatives first appear in snapshot 2.0.0 (2024-05-03), and 3.0.0 (2025-04-01) is the most recent published one, so it is pinned. Every file is read through the address of this snapshot, and its `id` is printed at the end.
8	
9	The claims file (`claims/brands-2024.yaml`) was written from the version of record with its Methods, supplement legends and tables, and the paper's code. Letters in parentheses, such as (V) or (T), are the shared methods of its header. Main results use the Methods; choices that only the code makes are variants, and are labelled so.
10	
11	This notebook holds the two claims that need cross-validated fits; the others, the data check and the findings are in `reproduce_brands_2024.ipynb`.
12	
13	| Claim | Where in the paper | |
14	|---|---|---|
15	| `electrodes-visually-responsive` | Methods, Data summary | tested in the other notebook |
16	| `electrodes-category-selective` | Methods, Data summary | tested in the other notebook |
17	| `fig3c-category-scaling` | Figure 3C | tested here |
18	| `s1a-dn-against-two-channel` | S1A Fig | tested here |
19	| `fig4a-transient-sustained` | Figure 4A | tested in the other notebook |
20	| `fig4b-time-to-peak` | Figure 4B, circle markers | tested in the other notebook |
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import yaml,collections
a=yaml.safe_load(open('brands-2024-01.yaml'));c=yaml.safe_load(open('brands-2024.yaml'))
ids=[x['id'] for x in c['claims']];o=a['outcomes']
print(len(ids),len(o),set(ids)^{x['claim'] for x in o},collections.Counter(x['outcome'] for x in o))
print('assumed',[x['claim'] for x in o if x.get('assumed')]);print('seed',[x['claim'] for x in o if x.get('seed_sensitive')])
for i,f in enumerate(a['findings'],1): print(i,f['kind'],f.get('severity'),f.get('output'),f.get('versions'),f.get('fixed_in'))
r=a['verifications'][0]['results'];print(len(r),collections.Counter((x['agrees'],x['outcome']) for x in r))
E
python3 $TMPDIR/c.py
python3 - <<'E'
import json
for f in ['reproduce_brands_2024','cross_validation']:
    for i,c in enumerate(json.load(open(f+'.ipynb'))['cells']):
        if c['cell_type']=='code': print(f[:5],i,c.get('id'),c['metadata'],end=' ; ')
E
echo; grep -n "electrodes.txt\|coordinates\|varea\|area" ecog_adaptation.py | head -40
grep -n -o -i ".\{200\}nuisance.\{250\}\|.\{250\}trade.\{0,3\}off.\{200\}\|.\{200\}subset of these electrodes.\{200\}\|.\{250\}lesser degree.\{100\}\|.\{200\}faster decay after.\{150\}\|.\{250\}offset responses.\{200\}\|.\{200\}across time samples.\{200\}" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

# Verifier report, round 2: Brands et al. (2024), OPENNEURO:ds004194 v3.0.0

Cell indices refer to `reproduce_brands_2024.ipynb` unless marked CV (`cross_validation.ipynb`). I did not re-run the notebooks or download any data.

## 1. Outcomes and assumptions

The claims file has 30 claims and the attempt record has 30 matching outcomes: 25 reproduced, 4 partially reproduced, 1 not reproduced. **I agree with all 30.** This includes the two that changed after round 1, `fig5b-second-response-shape` (now partial) and `fig7c-exponent` (now not reproduced).

**The exponent n: weighing the new variant (cells 16, 74).** With the shift held at 30 samples and the fit converged, n is 0.72/0.97/0.91, which would be "reproduced". My round-1 sentence "No reading supports the claim for LOTC" still holds for the claims file's two readings, but not for this variant. I keep "not reproduced" for three reasons:
- The variant fixes a parameter that the Methods say is fitted, and fixes it at an arbitrary start value.
- It fits worse than the free-shift fit, whose summed error is 0.959 of the variant's in the median.
- It is outside the claims file's readings.

It does show that n is fragile. "Fixed" and "sum" share the same objective and constraint and differ by only 0.6% in median error, yet give different orders of n.

**Outcomes marked `assumed: true` (7)**

| Claim | Stated | Reasonable |
|---|---|---|
| electrodes-category-selective (selection within the 79) | yes | Yes. The paper says "A subset of these electrodes". One of the authors' 26 (G03) contradicts it, and this is disclosed. |
| fig4c-fwhm (authors' list) | yes | Yes |
| fig5b-second-response-shape (reading (b) of decay) | partly | Yes, but a second dependence is not listed; see section 3, item 1. |
| fig6b-average-recovery (authors' list) | yes | Yes |
| fig7c-exponent (residual at all samples, shift fitted) | yes | Yes |
| s1bc-two-channel-response-shape (533 ms stimulus) | yes | Yes |
| s1d-two-channel-recovery (authors' list) | yes | Yes. The main reading passes by only 5.25 against 5.03 points (cell 101). The summed residual, the stored fits and the held-shift fit support it more clearly. |

The three `seed_sensitive` flags match the printed letters (cells 32, 51, 101).

**Where the claims file misreads the paper or is stricter than it**
- **fig4c-fwhm-grows-with-duration:** the paper's "to a lesser degree" is about growth, but the criterion compares mean differences.
- **fig5b, reading (a):** the area measure includes the peak, which the paper names as a separate cause.
- **s1bc:** the criterion counts an offset maximum of any size. The Discussion says only that "we did not observe strong stimulus offset responses", so small bumps in the data do not contradict the paper. The author's question about a margin is justified, and a margin would probably give "reproduced".

## 2. Sentences the outputs do not support

**Bearing on a conclusion**

1. **Attempt record, finding 11:** "Together these move average recovery by 1 to 3 points and change no outcome." This is false for fig5b. In cell 45, the row "all of the code's choices | (b) time to half" gives RRRRR against PPPPP in the main row.
2. **Attempt record, finding 17:** "Under the claim's seed they give the same outcomes". This is false for fig5b. In cell 45, "first response (b) | (b) time to half" gives RRPPR, so the claim's own seed gives "reproduced" (1.086 against 1.079).
3. **Attempt record, finding 2:** "the claims tested with the authors' stored parameters have the same outcomes as with new fits to the correct input." This is false for n as now adopted. In cell 74 the stored fits give PPPPP and the adopted vector fits give NNNNN. It holds only against new fits with the summed residual.
4. **CV cell 11:** "p is 0.046 to 0.142, never below 0.01". This is true for separately drawn electrodes only.
   - The paragraph also cites the same-electrodes test ("p 0.034 … still above 0.01").
   - That test reaches **0.005** at seed +3000 (CV cell 10), and this is not mentioned.
   - The record's notes and its response ("none reaches 0.01") have the same omission. The outcome stands, because the code's test draws electrodes separately.
5. **Cell 105:** "under the claims' own seeds only the exponent n changes its outcome". Cell 104 runs eight claims. It does not run six other claims that use the DN fits (s2, s4-s5, fig8-dn, fig8c-dn-overestimates, s7-s8, fig9) or the two cross-validated ones. The sentence should say "of the eight claims tested".
6. **Cell 135:** "Two outcomes are fragile". Three are marked seed-dependent. The omitted one, s1d, has the narrowest margin.
7. **Cell 135:** "Holding the shift reverses the order of n between areas." **README:** the order "depends on whether the shift of the model is fitted … or held, as in the code."
   - Only the held *and converged* variant puts both higher areas above V1-V3.
   - The code's own held-shift fits give 1.04/1.05/0.96, with LOTC lowest (cell 74).

**Minor**

8. **Cell 114:** "The area labels in the same rows are not affected: the notebook takes them by name from `electrodes.txt`."
   - The main analysis takes areas from the list's own `varea` column (cell 1, `LIST79`). Only the rule-based selection uses `electrodes.txt`.
   - No cell prints a row-by-row comparison. The matching counts in cell 9 (200 ms rows) support the conclusion indirectly.
9. **README:** "Epochs cut from the broadband files equal the authors' epoch files". Cell 3 compares one channel per patient.
10. **Cell 123:** "so the files come from a *later* run of the script". The settings come close to the stored values (0.547/0.555 against 0.540/0.547), but nothing shows the order of the runs.
11. **README:** LOTC does not differ from V1-V3 "in response shape". Only time-to-peak and the width at 533 ms were tested (cell 107).
12. **README:** "about 7 minutes". Cell 134 prints 8.2.
13. **Attempt record, fig5b deviation:** the peak-divided area "agrees with (b)". This is not so for the atlas-labelled electrodes, where it gives RRRPR against PPPPP (cell 45).

I found no other unsupported sentence in the Result cells, summaries, README or outcome notes.

**My round-1 reasons in the record.** They are given in my words, shortened, with the right outcomes and agreement flags. Four omissions matter somewhat:
- **fig5b:** the sentence about dividing by the peak is dropped, so "LOTC then shows no faster decay" has lost its premise. My statement that the RRRRR rows should not count as independent evidence is also missing.
- **fig7c-exponent:** the evidence for mislabelling (published "n" close to the stored scale) is missing.
- **s1bc:** "The authors' stored fits give P under both readings" is missing.
- **fig4c-fwhm-grows:** "Rank correlation does favour LOTC (0.94 against 0.70)" is missing.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 decay confounded with peak | Resolved, with the remaining item 1 below |
| B2 choice of residual for n | Resolved: vector leads, the reason is stated, stored Figure 7C values are printed |
| B3 growth of the width | Resolved in the notebook and record. The README table shows plain "Reproduced" without the caveat. |
| B4 offset measure | Resolved as far as the criterion allows: sizes, intervals and times are printed (cell 98) |
| B5 electrode pool and d' window | Resolved: 36 combinations, none matches all three counts (cell 12) |
| B6 area and patient confounded | Resolved by disclosure and a within-patient bootstrap (cell 107). The limitation itself remains. |
| B7 borderline p-values | Resolved for the two claims named |
| B8 convergence | Resolved for the eight claims in cell 104 |
| B9 single fold draw | Resolved for the deciding comparison (CV cell 10). For fig3c it is disclosed only. |
| B10 hand-assigned electrodes | Resolved by disclosure |
| Broadband checked in one patient | Resolved: r at least 0.9992 in 12 electrodes (cell 7) |

**What remains that bears on a conclusion**
1. **fig5b** also rests on the plain mean for the first response. With the code's running average the claim's own seed gives "reproduced". Add this to the assumption, and correct findings 11 and 17.
2. **s1a:** report the same-electrodes p of 0.005 at one fold draw.
3. **Finding 2:** except n from "the same outcomes".
4. **Held-shift check:** limit the heading of cell 105 to the claims tested, or run the other six DN claims.
5. **Summary:** name s1d as fragile, and correct the sentence on holding the shift.
6. **All LOTC against V1-V3 claims** stay limited by the patient confound. This is stated adequately.

None of these changes an outcome.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the coordinates in `electrodes_visuallyResponsive_manuallyAssigned.txt`.

- **Does the named cell show it?** Yes. The output `finding-coordinates` is cell 113, and it prints:
  - 14 of 38, 0 of 7, 3 of 15 and 16 of 25 mismatched rows, which is 33 of 85.
  - A largest error of 142 mm (PT01 of sub-p11).
  - A match to row `electrode_idx` of `coordinates.txt` in every row.
  - Median distances to the BIDS position of 7.0, 11.0 and 15.6 mm for the listed values, against 1.4, 4.3 and 3.8 mm by name.
- **Not shown by that cell:** "The area labels are not affected" (section 2, item 8).
- **Is `critical` right?** Yes. Positions are filed under the wrong electrode, the values look plausible, and nothing in the file reveals it. An analysis of location that takes them as given comes out wrong. Two limits are worth adding to the finding:
  - Some errors are small. The three sub-p11 grid examples printed are off by one neighbouring contact, about 2 to 3 mm.
  - No claim tested here uses the coordinates.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check. Only 3.0.0 was read.

## End of run

12 turns, 2 minutes, $2.27 at API prices, result: success.
