# mikkelsen-2017 · verifier-2 · run 52003537151

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | xargs ls -la; cat round-1-report.md
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 20:22 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 20:22 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.env
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 20:22 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 20:22 ./.github
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 20:22 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 20:22 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 20:22 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 20:22 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 20:22 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 26 21:15 ./.yarnrc
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cat mikkelsen-2017-01.yaml README.md
```

```
<persisted-output>
Output too large (41.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9fda125d-8e47-4e17-af56-a4ae1ae71efa/tool-results/btegm3tua.txt

Preview (first 2KB):
schema_version: 3
id: mikkelsen-2017-01
datasets:
- archive: openneuro
  id: ds004348
  version: 1.0.5
  doi: 10.18112/openneuro.ds004348.v1.0.5
  relation: primary
paper: doi:10.1186/s12938-017-0400-5
date: '2026-12-26'
entry: mikkelsen-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat mikkelsen-2017.yaml
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9fda125d-8e47-4e17-af56-a4ae1ae71efa/tool-results/b5hqw1s54.txt

Preview (first 2KB):
# Claims for Mikkelsen, Villadsen, Otto & Kidmose (2017), BioMedical Engineering OnLine 16,
# "Automatic sleep staging using ear-EEG", doi:10.1186/s12938-017-0400-5, on OpenNeuro ds004348
# ("Ear-EEG Sleep Monitoring 2017 (EESM17)").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: paper/10.1186-s12938-017-0400-5.txt, the open access article as served by Europe PMC
# (PMC5606130, JATS XML flattened to text), with its Methods, Results, legends and Appendices A and
# B. The paper has no separate supplement. No PDF was supplied. The flattened text drops the
# displayed equation of the three derivations, so it was read in the JATS XML from Europe PMC. The
# images of Figures 3, 4, 5, 7 and 8 were read from the publisher's site.
# Figures 2 (scheme of the cross validation) and 6 (confusion matrices) could not be fetched (the
# publisher's server returned errors) and were not seen. Their legends were read. Figure 6 holds
# per-stage sensitivities and specificities that the text does not print, so the claims on it rest
# on the text alone.
# Figure 4 prints no numbers. Its values below were measured from the pixels of the image: the kappa
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > nb.txt
import json
n=json.load(open('reproduce_mikkelsen_2017.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n=== [{i}] {c['cell_type']} exec={c.get('execution_count')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out',o['output_type'])
        if 'text' in o: print(''.join(o['text']))
        d=o.get('data',{})
        if 'text/plain' in d: print(''.join(d['text/plain']))
        if o['output_type']=='error': print(o['evalue'])
E
wc nb.txt
```

```
1356 14021 94098 nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "mikkelsen-2017-01.yaml"
}
```

```
1	schema_version: 3
2	id: mikkelsen-2017-01
3	datasets:
4	- archive: openneuro
5	  id: ds004348
6	  version: 1.0.5
7	  doi: 10.18112/openneuro.ds004348.v1.0.5
8	  relation: primary
9	paper: doi:10.1186/s12938-017-0400-5
10	date: '2026-12-26'
11	entry: mikkelsen-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 701 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "mikkelsen-2017.yaml"
}
```

```
1	# Claims for Mikkelsen, Villadsen, Otto & Kidmose (2017), BioMedical Engineering OnLine 16,
2	# "Automatic sleep staging using ear-EEG", doi:10.1186/s12938-017-0400-5, on OpenNeuro ds004348
3	# ("Ear-EEG Sleep Monitoring 2017 (EESM17)").
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: paper/10.1186-s12938-017-0400-5.txt, the open access article as served by Europe PMC
8	# (PMC5606130, JATS XML flattened to text), with its Methods, Results, legends and Appendices A and
9	# B. The paper has no separate supplement. No PDF was supplied. The flattened text drops the
10	# displayed equation of the three derivations, so it was read in the JATS XML from Europe PMC. The
11	# images of Figures 3, 4, 5, 7 and 8 were read from the publisher's site.
12	# Figures 2 (scheme of the cross validation) and 6 (confusion matrices) could not be fetched (the
13	# publisher's server returned errors) and were not seen. Their legends were read. Figure 6 holds
14	# per-stage sensitivities and specificities that the text does not print, so the claims on it rest
15	# on the text alone.
16	# Figure 4 prints no numbers. Its values below were measured from the pixels of the image: the kappa
17	# axis has 266 pixels from 0 to 1, so the reading is good to about 0.005 in kappa and 0.5 points in
18	# percent correct.
19	#
20	# Code: the paper links none. The scoring code is "available from the corresponding author (KM) upon
[... 558 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Mikkelsen et al. (2017) from OpenNeuro ds004348
2	
3	Tests the findings of [Mikkelsen et al. (2017)](https://doi.org/10.1186/s12938-017-0400-5), "Automatic sleep staging using
4	ear-EEG", on [OpenNeuro ds004348](https://openneuro.org/datasets/ds004348/versions/1.0.5), snapshot 1.0.5: one night of ear-EEG
5	and partial polysomnography from nine subjects, with manual sleep scoring.
6	
7	| Claim | Outcome |
8	|---|---|
9	| recording-amount | reproduced |
10	| sleep-quality-reports | reproduced |
11	| rejected-electrodes | not reproduced |
12	| fig7-known-bad-electrodes | blocked, data missing |
13	| fig3a-stage-spectra | reproduced |
14	| fig3b-sleep-events | blocked, methods underspecified |
15	| fig4-leave-one-out | reproduced |
16	| fig4-total | reproduced |
17	| fig4-individual | reproduced |
18	| abstract-kappa-range | reproduced |
19	| fig4-kappa-ordering | reproduced |
20	| table2-leave-one-out | reproduced |
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "limit": 700
}
```

```
1	
2	=== [0] markdown exec=None
3	# Mikkelsen et al. (2017), automatic sleep staging using ear-EEG, on OpenNeuro ds004348
4	
5	Paper: Mikkelsen KB, Villadsen DB, Otto M, Kidmose P (2017). Automatic sleep staging using ear-EEG.
6	BioMedical Engineering OnLine 16:111, [doi:10.1186/s12938-017-0400-5](https://doi.org/10.1186/s12938-017-0400-5).
7	
8	Dataset: [OpenNeuro ds004348](https://openneuro.org/datasets/ds004348/versions/1.0.5), snapshot 1.0.5
9	(doi:10.18112/openneuro.ds004348.v1.0.5). The paper cites no snapshot (it links a zip file on
10	eareeg.org), so the most recent one is pinned. The CHANGES file says that 1.0.2 repaired the sleep
11	recordings of subjects 2 and 3, which is a further reason not to use an earlier one. Every file is
12	streamed from its pinned address, and the ids of the files read are printed below.
13	
14	Claims: `claims/mikkelsen-2017.yaml`, written from the open access article as served by Europe PMC.
15	"P1" to "P8" and "O1" to "O7" below are the pipeline steps and open details listed there.
16	
17	| Claim | Tested here |
18	|---|---|
19	| recording-amount | tested |
20	| sleep-quality-reports | tested |
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "offset": 701
}
```

```
701	other readings 706 s
702	
703	
704	=== [29] markdown exec=None
705	## fig4-leave-one-out
706	
707	> With leave-one-subject-out cross validation, staging from ear-EEG agrees with the manual scoring with a pooled kappa of about 0.45 for five stages, 0.46 for three and 0.52 for two, with about 60%, 70% and 84% of epochs correct.
708	
709	`thr` leaves out all 18 electrodes above the threshold, `alt` uses other band limits, a 90% edge and a smoothed F26, `no-F32-F33` is reading (b) of O3, and "all 99" is reading (b) of O4.
710	
711	=== [30] code exec=18
712	T4_lea = show4("leave-one-out")
713	--- out stream
714	                               k5     k3     k2      %5      %3      %2  all six within 10%  k5 within
715	paper (read from Figure 4)  0.450  0.460  0.520  60.000  70.000  84.000                True       True
716	main, seed + 0              0.457  0.477  0.517  60.999  70.742  83.968                True       True
717	main, seed + 1000           0.452  0.468  0.523  60.756  70.364  84.170                True       True
718	main, seed + 2000           0.443  0.466  0.517  60.256  70.445  83.941                True       True
719	main, seed + 3000           0.445  0.462  0.514  60.216  69.960  83.900                True       True
720	main, seed + 4000           0.450  0.471  0.524  60.661  70.688  84.345                True       True
[... 637 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/im"; python3 -I - <<'E'
import json,base64,os,re
n=json.load(open('reproduce_mikkelsen_2017.ipynb'))
tags={}
for i,c in enumerate(n['cells']):
    t=c['metadata'].get('tags',[])
    if t: tags.setdefault(tuple(t),[]).append((i,c['cell_type'][0]))
    for j,o in enumerate(c.get('outputs',[])):
        d=o.get('data',{})
        if 'image/png' in d: open(os.environ['TMPDIR']+f'/im/{i}.png','wb').write(base64.b64decode(d['image/png']))
        if o['output_type']=='error' or o.get('name')=='stderr': print('ERR',i)
print(tags)
y=open('mikkelsen-2017-01.yaml').read()
al={x for k in tags for x in k}
print([o for o in re.findall(r'^  output: (.*)$',y,re.M) if o not in al])
print({s:y.count('severity: '+s) for s in('critical','major','minor')}, 'question' in y)
ids=re.findall(r'^- id: (.*)$',open('mikkelsen-2017.yaml').read(),re.M)
v=y.split('verifications:')[0]
oc=re.findall(r'^- claim: (.*)\n  outcome: (.*)$',v,re.M)
from collections import Counter
print(len(ids),[a for a,_ in oc]==ids,Counter(b for _,b in oc), len(re.findall(r'^  - claim:',y,re.M)))
E
ls $TMPDIR/im; echo $TMPDIR; cat eareeg.py
```

```
{('sanity',): [(4, 'c')], ('finding-night-fdt-is-wake',): [(6, 'c')], ('finding-recording-duration',): [(7, 'c')], ('finding-scoring-onset',): [(8, 'c')], ('finding-no-bad-channel-marks',): [(9, 'c')], ('finding-subject-numbering',): [(10, 'c')], ('finding-channel-types',): [(11, 'c')], ('finding-diary-entries',): [(12, 'c')], ('claim:recording-amount',): [(14, 'c')], ('claim:sleep-quality-reports',): [(17, 'c')], ('claim:rejected-electrodes',): [(20, 'c')], ('claim:fig3a-stage-spectra',): [(24, 'c')], ('fig3a-artefacts',): [(25, 'c')], ('claim:fig4-leave-one-out',): [(30, 'c')], ('claim:fig4-total',): [(33, 'c')], ('claim:fig4-individual',): [(36, 'c')], ('claim:abstract-kappa-range',): [(39, 'c')], ('claim:fig4-kappa-ordering',): [(42, 'c')], ('claim:table2-leave-one-out',): [(46, 'c')], ('claim:table2-total',): [(49, 'c')], ('claim:table2-individual',): [(52, 'c')], ('claim:table2-one-eared-subject',): [(55, 'c')], ('claim:fig5-subject-7',): [(58, 'c')], ('claim:fig6-nrem1-hardest',): [(61, 'c')], ('claim:fig6-nrem2-nrem3-well-identified',): [(64, 'c')], ('claim:fig6-sleep-wake',): [(67, 'c')], ('claim:neighbour-effect',): [(70, 'c')], ('claim:cohort-of-30',): [(73, 'c')], ('blocked-claims',): [(76, 'c')]}
[]
{'critical': 0, 'major': 3, 'minor': 4} True
22 True Counter({'reproduced': 16, 'blocked': 3, 'not_reproduced': 2, 'partially_reproduced': 1}) 22
24.png
42.png
58.png
73.png
/tmp/claude-1001
"""Ear-EEG sleep staging on OpenNeuro ds004348, snapshot 1.0.5 (Mikkelsen et al. 2017).

Loading, the electrode rejection rule, the 33 features of Table 1 and Appendix B on three ear
derivations, the bagged trees and the three cross validations. Where a parameter comes from:

- "claims Pn/On": the staging pipeline and open details in claims/mikkelsen-2017.yaml, which cite
  the paper's Methods and Appendix B.
- "Imtiaz 2014": reference 32 of the paper (doi:10.1007/s10439-014-1085-6), section "SEFd".
- "Figueroa 2012": reference 29 (doi:10.1186/1472-6947-12-8), Methods.
-
[... 477 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "Table 2|specificity|6% points|contiguous|NaN|72, resulting|mV|V\^|10.{0,20}35|cohort|scattered|5-stage|ear plug|useable" paper/*.txt | cut -c1-1200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 262,400p paper/*.txt | cut -c1-300 | paste -sd'|' | cut -c1-5000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/58.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/24.png"
}
```

Result: no output.

**Agent**

Cell numbers are 0-based indices in the notebook I have now. They have shifted since round 1. I read the outputs, `eareeg.py`, the claims file and the paper text, and did not download data or re-run anything.

## 1. Outcomes

The claims file has 22 claims and the attempt record has 22 outcomes with the same ids: 16 reproduced, 1 partially reproduced, 2 not reproduced, 3 blocked. **I agree with all 22.**

| Claim | Outcome | Basis |
|---|---|---|
| recording-amount | reproduced | Cell 14: all five values are within tolerance. |
| sleep-quality-reports | reproduced | Cell 17: 1, 5 and 3 answers; 9 of 9 subjects slept. |
| rejected-electrodes | not reproduced | Cell 20: 39 under (a) and 18 under (b), against 12.6 to 15.4. |
| fig7-known-bad-electrodes | blocked | The list of known bad electrodes is not available. |
| fig3a-stage-spectra | reproduced, rests on the averaging | Cell 24: holds under (b) normalized; (a) alone would be partial. |
| fig3b-sleep-events | blocked | The events are not identified; cell 76 finds no matching event names. |
| fig4-leave-one-out, fig4-individual | reproduced | Cells 30 and 36: all six values are within tolerance in every run. |
| fig4-total | reproduced, rests on O5 (a) | Cell 33: every O5 (a) run passes and every O5 (b) run fails. |
| abstract-kappa-range | reproduced, marginal | Cell 39: three of five seeds pass, including the claim's own. |
| fig4-kappa-ordering | reproduced, rests on O5 (a) | Cell 42: both parts hold for all five seeds. |
| table2-leave-one-out, table2-total, table2-individual | reproduced | Cells 46, 49 and 52: all means are within tolerance. |
| table2-one-eared-subject | reproduced | Cell 55. |
| fig5-subject-7 | reproduced | Cell 58: 0.754 to 0.765. |
| fig6-nrem1-hardest | reproduced | Cell 61: 7.09%, lowest sensitivity throughout. |
| fig6-nrem2-nrem3-well-identified | reproduced under (b) | Cell 64: (a) fails and (b) holds in every run. |
| fig6-sleep-wake | not reproduced | Cell 67: neither reading has both values in tolerance. |
| neighbour-effect | partially reproduced | Cell 70: all O5 (a) means are outside 5.4 to 6.6, and all rises are positive. |
| cohort-of-30 | reproduced | Cell 73: 0.476 to 0.536, above the n=8 value in every fit. |
| fig8-feature-elimination | blocked | Cell 76: 97,900 forests, about 20 h. |

**Assumptions.** Every outcome marked `assumed: true` states its assumptions, directly or by pointing to the claims whose runs it shares. I find them reasonable:
- **Electrodes:** the 14 left out match Table 2's count for every subject. The choice depends on using the mean density (section 2, item 2). The `thr` variant leaves the Figure 4 and Table 2 outcomes unchanged.
- **Features and trees:** the alternatives are run, and only abstract-kappa-range would change (0.422 without F32 and F33).
- **O5 (a):** it is supported by the Methods text and by Figure 4.
- **Figure 3a average:** it is reasonable given cell 25, and the record says that pooled means would give a partial outcome.
- **Cohort resamples:** five per size is arbitrary, but it is stated and now tested with 25.

I found no place where the claims file clearly misreads the paper. It expects NaN marks because the paper says so; the snapshot has none (cell 9).

## 2. Text against outputs

The numbers in the "Result" conclusions match the printed outputs. These sentences are not fully supported:

1. **fig8 notes:** "At the 1.5 to 4.3 s timed per forest in several runs that is 20 to 25 hours". Cell 76 prints 1.56 to 3.61 s and 20 h. The 4.3 s and 25 h come from runs not shown in this notebook.
2. **Cell 21 and the rejected-electrodes notes:** "The rule still finds the paper's electrodes". Cell 20 shows matching counts per subject only, and the paper does not say which electrodes it rejected. Cell 20 also prints that the 14 highest values by the median are not the same 14 ("False"), which neither text reports. "Gives the paper's count of useable electrodes for every subject" would be supported.
3. **README:** "the count of epochs and stages against Table 2". Table 2 has no stage counts, so only the epochs were compared.
4. **Cell 5:** "The stages explain delta power best when the first epoch is at or shortly after 'Lights Off'". For subject 8 the best shift is -10 s (cell 4). The clock conclusion is unaffected.
5. **Finding 6:** "channels.tsv gives every channel the type EEG and the unit microvolt". Cell 11 prints this for subject 1 only.
6. **Finding 2:** "the sidecar describes no onset column". Cell 8 prints this for subject 1 only.

None of these changes an outcome. The Summary table (cell 77), the README table and the attempt record agree on all 22 outcomes. The other Summary sentences are supported.

**My round-1 reasons.** They are given faithfully, close to verbatim, with my numbered problems merged in. The cell numbers are those of the round-1 notebook, as the record says. Two differences:
- **neighbour-effect:** "With all 99 features per split the rise would be about 5.2 to 5.5" drops my condition, "If the scattered result stayed the same". My statement was a conditional estimate for reading (b). The condition should be restored.
- **fig6-sleep-wake:** problem 11 is given only in part, leaving out that P1 expects NaN marks. Finding 3 covers that point.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. O1, O3, O4 not run with scattered subsets | Resolved for one seed (cell 70). No O5 (a) variant is inside the tolerance. |
| 2. neighbour-effect depends on O5 | Resolved by disclosure. The deviations say that O5 (b) would give reproduced. |
| 3. C4-A1 reversal unexplained | Resolved (cell 25). Subject 8 holds 0.95 and 0.98 of the NREM2 and NREM3 power used for normalizing. The order returns without the top 0.1% of epochs, or without that subject. "Probably artefacts" is suitably hedged. |
| 4. Predictive values in fig6-sleep-wake | Resolved. It is offered as a likely, unconfirmed explanation and as a question for the authors. |
| 5. Loose cohort fit | Resolved. All 25 resamples give 0.508 and 0.498, with intervals inside the tolerance. The text says that the intervals do not cover which nine subjects were recorded. |
| 6. Electrode count taken from the paper | Already stated; no action was needed. |
| 7. Median over segments discarded | Resolved (cell 20: none above the threshold), apart from the unreported "False" in section 2, item 2. |
| 8. Identical diary answers | Resolved (cell 18 and finding 7). |
| 9. Assumed feature definitions | Resolved by disclosure, including the 0.422. |
| 10. F26 smoothing crosses folds | Resolved by disclosure in cell 0 and the helper. |
| 11. Claims file against data | Resolved. The 17.1% wake share is printed (cell 67) and the missing NaN marks are a finding. |

**What remains that bears on a conclusion**
- **neighbour-effect:** reading (b) gives 5.38 (`alt`) and 5.37 (all 99 features) against a bound of 5.4, for one seed each. Another seed could cross it. The record says so, and the assumed pipeline stays outside under all five seeds (4.88 to 5.16).
- **fig3a-stage-spectra:** the outcome still depends on which average the paper used.
- **fig4-total, fig4-kappa-ordering and neighbour-effect:** these depend on how the 20 subsets were cut, which only the authors can settle.
- **abstract-kappa-range:** the outcome is sensitive to the seed, and is marked so.
- **cohort-of-30:** only the main pipeline was extrapolated. This is stated in the response to my round-1 reason, but not in the outcome's notes or deviations.

## 4. Critical findings

No finding is rated `critical`: three are `major`, four are `minor`, and the rest carry no severity.

I would not raise any of them to `critical`. The closest is finding 1, the wake recording filed as the night's `.fdt` for subjects 2 and 3. Cell 6 shows it: the file ids are identical, with 1.01 and 1.00 h in the `.fdt` against 8.01 and 9.12 h inside the `.set`. The mismatch in length and channel count reveals the problem, and the correct night is in the `.set`, so `major` is right. Finding 2 (scoring onsets) is also rightly `major`, because the README documents where the scoring begins.

## End of run

15 turns, 1 minutes, $1.22 at API prices, result: success.
