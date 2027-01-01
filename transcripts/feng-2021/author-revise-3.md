# feng-2021 · author-revise-3 · run 53118472814

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R entries/feng-2021 | head -80; ls transcripts/feng-2021
```

**Agent calls Bash**

```bash
cat transcripts/feng-2021/verifier-3-report.md; git status --short | head
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/243ad054-7296-4e3c-8d19-3114ac07cd88/tool-results/bvywbf2u8.txt

Preview (first 2KB):
Fri Jan  1 09:29:23 UTC 2027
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
[... 19 more lines not kept]
```

```
**Round 3 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

The claims file has 39 claims and the attempt record has 39 outcomes: 18 reproduced, 11 partially reproduced and 10 not reproduced. One outcome carries a `proposed` change, and I reviewed only that one. Cell numbers are 0-based indices in the current notebook.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| `fig4c-ii-correlation-grows` | reproduced (now partially reproduced) | Yes | – | In the reading used for the other two Figure 4C claims, r is higher for blocks 5-6 than for blocks 1-2 in both regions: L.STG 0.125→0.472, L.IFGtri 0.303→0.411 (cells 135, 138 and 139). The criterion asks for nothing more. |

## Checks

**1. The numbers derive from the data.**
- The fits come from this entry's own searchlight and ROI results (cell 126). Accuracy comes from the behaviour table (cell 133). No deposited fit or correlation is used.
- Blocks 1-2 and 5-6 are matched to the correct fit windows and accuracy columns in cells 138 and 139.
- I parsed the printed correlations of cell 135. All 48 readings match cell 138.
- My recount gives the same totals as cell 139: r grows in both regions in 34 of 48 readings, in L.STG in 47 and in L.IFGtri in 34.
- It also grows in both regions in all four readings with the deposited clusters, log RDM and Pearson's r, and in all 16 with whole AAL2 regions.
- I read the bootstrap code and found no error. I could not re-run it, because the participant-level values are not printed.

**2. The choice was not made to reach this result.**
- The reading was fixed in round 1 for `fig4c-ii-brain-behaviour`, because it meets that claim's criterion. It was then applied to `fig4c-rb-no-brain-behaviour`, where it goes against the paper. This proposal extends it to the third claim.
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "^#\|step 6\|round 3\|verifications\|proposed\|Author.*Time" docs/protocol.md | cut -c1-260; ls -la entries/feng-2021 entries/feng-2021/*/; grep -rln "fig4c-ii-correlation-grows" --include=* entries registry data targets attempts 2>/dev/null; ls
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
205:(step 6).
215:### 1. Establish what can be tested
304:     (step 6; see also chance levels, under "Record the attempt").
354:     claims file (reader, step 6), and a later run, `author-answers`,
374:### 2. Check the data against its description
398:### 3. Write the entry
440:  2026-11-06 an author run was killed nine times this way, each time on its
483:### 4. Lock, check and run
503:### 5. Record the attempt
549:- **`proposed`**: on an outcome, a change of outcome found after the last
639:### 6. Hand over for verification
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(git grep -l "^verifications:" | grep feng-2021 | head -1); echo "$F"; wc "$F"; grep -n "fig4c-ii-correlation-grows\|proposed\|shared reading\|round" "$F" | cut -c1-300; git grep -l "correlation-grows"; cat entries/feng-2021/README.md
```

```
attempts/feng-2021-01.yaml
  1694  18358 119025 attempts/feng-2021-01.yaml
136:    within tolerance. On raw frequencies the values are 0.965 and 0.966, which round to the paper's 0.97,
715:- claim: fig4c-ii-correlation-grows
718:  output: claim:fig4c-ii-correlation-grows
720:  notes: 'This is the outcome verified in round 2, and a change to reproduced is proposed for a third round.
745:    left IFG. On the one combination of the other two claims it would be reproduced, which is proposed. One
753:  proposed:
766:      of the change. The analysis is in the second cell tagged claim:fig4c-ii-correlation-grows.
1318:  - claim: fig4c-ii-correlation-grows
1598:    reason: I agree with all 39 stated outcomes. I disputed this outcome in round 1 and it now matches mine.
1617:    reason: I agree with all 39 stated outcomes. I disputed this outcome in round 1 and it now matches mine.
1624:  - claim: fig4c-ii-correlation-grows
1635:      Looking for a reason for that rule, none was found in the criterion, so reproduced is proposed for a
1636:      third round, on the reading of the other two claims. A new cell counts the readings in which r grows
1642:    reason: I agree with all 39 stated outcomes. I disputed this outcome in round 1 and it now matches mine.
attempts/feng-2021-01.yaml
claims/cavanagh-2018.yaml
claims/feng-2021.yaml
entries/feng-2021/reproduce_feng_2021.ipynb
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,735p docs/protocol.md; sed -n 805,830p docs/protocol.md
```

````
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.

### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
near a threshold can move when a random split changes.

`run` keeps a stamp of what it ran from beside the executed copies in
`executed/<name>/`. When nothing it reads has changed since (the entry's files,
which name its Python and its datasets' versions), `run` and `all` reuse those
copies, say so, and execute nothing; `--fresh` executes all the same. A run of
yours starts with the executed copies of the entry as it is, when a run of it
[... 251 more lines not kept]
````

**Agent calls Bash**

```bash
F=attempts/feng-2021-01.yaml; sed -n 1,60p $F; echo -----; sed -n 690,815p $F; echo ------; sed -n 1020,1330p $F
```

```
<persisted-output>
Output too large (33.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/243ad054-7296-4e3c-8d19-3114ac07cd88/tool-results/b8gakl52e.txt

Preview (first 2KB):
schema_version: 3
id: feng-2021-01
datasets:
- archive: openneuro
  id: ds003764
  version: "1.0.5"
  doi: 10.18112/openneuro.ds003764.v1.0.5
  relation: primary
paper: doi:10.1016/j.neuroimage.2021.118565
date: 2026-12-31
entry: feng-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
F=attempts/feng-2021-01.yaml; sed -n 1330,1694p $F
```

```
reason: In the reading that supports the II claim, RB L.IFGtri blocks 3-4 has r = 0.429, p = 0.018. The
      single-RDM log reading has no significant value (cell 103). (B4) The regions were selected for this
      interaction in the same participants.
    response: Changed from reproduced to not_reproduced. The claim is now judged on the reading that supports
      the claim about II learners. In the final run one correlation of the single-RDM log reading also falls
      just below 0.05 (IFG, blocks 1-2, r = -0.371, p = 0.044). The conclusion says that it is at the threshold.
  - claim: fig5a-ii-increasing
    agrees: true
    outcome: not_reproduced
    reason: 0/7 in the main model, largest t 3.43. The single best variant reaches 5/7 (cell 107). (B6) The
      complete mask keeps 30,116 of 68,870 voxels. (C) The share of each deposited cluster inside the complete
      and 54+ masks, and the statistic at each Table 1 peak, would show whether failures come from coverage
      or from weak effects.
    response: No change of outcome. Added a section on coverage, with the share of each deposited cluster
      inside both masks and the statistic at each peak of Table 1. The complete mask holds 56 to 82% of the
      voxels of each deposited stRSA map, and inside it only 2% of those of Figure 5A pass p 0.005, so the
      effect is weak where it can be tested. With the RDM over 80 trials added, three of 24 combinations reach
      four or five of seven regions.
  - claim: fig5a-ii-no-other-pattern
    agrees: true
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb'))
print(len(nb['cells']), nb['metadata'])
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i<4 or 124<=i<=142 or i>=160 or 'correlation-grows' in s or 'third round' in s: print('=====',i,c['cell_type'],c['metadata'],len(c.get('outputs',[])));print(s)
E
python3 $TMPDIR/d.py; sed -n 1,80p tools/entry.py; ls executed | grep feng-2021; git log --oneline | head -3; grep -n -A45 "feng-2021\|author-revise-3" .github/workflows/attempt.yml | head -150
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/243ad054-7296-4e3c-8d19-3114ac07cd88/tool-results/buyj0164a.txt

Preview (first 2KB):
167 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
===== 0 markdown {} 0
# Reproducing Feng et al. (2021) from OpenNeuro ds003764

Paper. Feng G, Gan Z, Yi HG, Ell SW, Roark CL, Wang S, Wong PCM, Chandrasekaran B (2021). Neural dynamics
underlying the acquisition of distinct auditory category structures. *NeuroImage* 244, 118565.
[doi:10.1016/j.neuroimage.2021.118565](https://doi.org/10.1016/j.neuroimage.2021.118565). The claims were written
from the author manuscript in PubMed Central (PMC8785192); the supplement was not available.

Dataset. [OpenNeuro ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5,
[doi:10.18112/openneuro.ds003764.v1.0.5](https://doi.org/10.18112/openneuro.ds003764.v1.0.5). The paper cites no
version. This is the newest published one, and the first versions lack the events files and the raw behaviour.

Files. The archive's API lists this snapshot wrongly, so the file list comes from the snapshot's git tag, and
each file is read from the archive by the S3 version whose size and MD5 the tag names (`ds003764.py`).

[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
F=attempts/feng-2021-01.yaml; sed -n 690,800p $F
```

```
(log RDM, same blocks, Pearson) three of the four correlations are positive with p < 0.05, in both regions:
    STG blocks 5-6 r = 0.472, IFG blocks 3-4 r = 0.378 and blocks 5-6 r = 0.411. The STG value for blocks
    3-4 is not significant (0.136), and no reading gives it (0.52 in the paper; at most 0.173 here). The whole
    AAL2 regions, which were not chosen on these data, give the same three, with one neural RDM per region
    (0.404, 0.504 and 0.491) and with the mean over spheres. With one RDM from the deposited clusters only
    the STG at blocks 5-6 is significant (0.369), so the outcome rests on the reading. Question for the authors,
    are the ROI fits one RDM per region or the mean of the searchlight map, in which voxels, over which blocks
    is accuracy taken, and which coefficient is reported?'
  deviations:
  - The images were processed with this entry's own code in place of SPM12, with an affine and diffeomorphic
    normalization to the MNI152NLin2009cAsym template in place of SPM's unified segmentation. The other steps
    follow the Methods (Univariate activation analysis, paragraphs 1 and 2).
  - The searchlight follows the Methods (stRSA, paragraphs 2 and 3), with the log-transformed RDM. The radius
    of 3 voxels and the averaging of a sound's t maps over the two blocks are those of the authors' script
    derivatives/stRSA_codes/stRSA_sl_LSS.m. The raw RDM, which that script uses, is shown.
  - Both readings of O10 are shown and differ. The criterion of the II claim takes any one combination of
    readings, and the one that supports it is the mean over spheres (a) with the log RDM, the same blocks
    and Pearson's r. The RB claim is judged on the same one. One neural RDM per region (b), which the Methods
    (stRSA, paragraph 3) describe, is shown.
  - Assumed as regions the two clusters of the deposited interaction map (derivatives/Brain_maps, Figure 4A),
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py | awk '/^===== /{p=($2>=133&&$2<=142)||$2>=164} p' | head -c 29000
```

```
===== 133 code {} 0
ACC = table("acc")
def correlations(k):
    for o, src, n in VAR:
        for an in ("same blocks", "all blocks"):
            for cn, f in (("Pearson", stats.pearsonr), ("Spearman", stats.spearmanr)):
                t = []
                for r in im.PEAKS: t.append(r+" "+", ".join("%+.3f (p %.3f)" % tuple(f(FIT[o, src, r, n][g == k, w], (ACC[g == k][:, w:w+2] if an == "same blocks" else ACC[g == k]).mean(1))) for w in (0, 2, 4)))
                print(f"({o[0]}) {src}, {n} RDM, {an}, {cn}: "+"; ".join(t))
print("Each region: blocks 1-2, 3-4, 5-6. (b) one RDM per region, (a) mean over spheres; dep: deposited clusters, sph: 9 mm spheres, aal: whole AAL2 regions.")
===== 134 markdown {} 0
### fig4c-ii-brain-behaviour

In II learners stronger neural representations in the left STG and left triangular IFG go with higher accuracy in the middle and late blocks.

> Individual differences in the robustness of neural representations were significantly correlated with individual learning success (i.e., categorization accuracies) among II learners in the L.STG (block 1-2: r = 0.31, P = 0.09, block 3-4: r = 0.52, P = 0.003, and block 5-6: r = 0.54, P = 0.002) and the L.IFGtri (block 1-2: r = 0.27, P = 0.14, block 3-4: r = 0.62, P < 0.001, and block 5-6: r = 0.44, P = 0.015)

(Results, Group differences in spatiotemporal dynamics of neural representations, paragraph 3; Figure 4C, upper panel)
===== 135 code {'tags': ['claim:fig4c-ii-brain-behaviour']} 0
correlations(0)
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/feng-2021 2>/dev/null; python3 $TMPDIR/d.py | grep '^=====' ; git diff --stat; grep -n "def \|fresh\|stamp" tools/entry.py | head -80; nproc; grep -n "correlation-grows" -A25 claims/feng-2021.yaml | head -60
```

```
total 1304
drwxr-xr-x 3 runner runner    4096 Jan  1 09:07 .
drwxr-xr-x 3 runner runner    4096 Jan  1 09:29 ..
-rw-r--r-- 1 runner runner     313 Jan  1 09:07 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 08:46 .venv
-rw-r--r-- 1 runner runner 1311641 Jan  1 09:07 reproduce_feng_2021.ipynb
-rw-r--r-- 1 runner runner     167 Jan  1 09:07 result.json
===== 0 markdown {} 0
===== 1 code {} 0
===== 2 markdown {} 0
===== 3 code {'tags': ['sanity']} 0
===== 124 code {'tags': ['claim:fig4a-rsa-interaction']} 0
===== 125 markdown {} 0
===== 126 code {} 0
===== 127 markdown {} 0
===== 128 code {'tags': ['claim:fig4b-rsa-profiles']} 0
===== 129 markdown {} 0
===== 130 markdown {} 0
===== 131 code {'tags': ['claim:rsa-slope-ii-faster']} 0
===== 132 markdown {} 0
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 296,352p docs/protocol.md; git grep -n -i "third round\|proposed\|18 reproduced\|18 are\|11 partial" -- entries/feng-2021 attempts/feng-2021-01.yaml summaries 'questions/feng*' | cut -c1-200; ls summaries | grep feng; python3 - <<'E'
import json
p='entries/feng-2021/reproduce_feng_2021.ipynb'
t=open(p).read();nb=json.loads(t)
for kw in ({'ensure_ascii':False},{'ensure_ascii':True}): print(t==json.dumps(nb,indent=1,**kw)+'\n', t==json.dumps(nb,indent=1,**kw))
E
python3 -c "
import json
nb=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb'))
for i in (135,138,139): print(''.join(o.get('text','') if isinstance(o.get('text',''),str) else ''.join(o['text']) for o in nb['cells'][i]['outputs']))"; cat executed/feng-2021/.clean-run.json
```

```
- `data_missing`: something the claim needs is not in the dataset and
     not public anywhere else, or for an outside input, not public. When the
     paper deposited it in another public archive, the claim is
     `data: elsewhere` instead (step 4).
   - `metadata_insufficient`: the data are there but cannot be interpreted or
     linked, for lack of a description, label, identifier or mapping.
   - `methods_underspecified`: neither the paper nor its code fixes the
     procedure well enough to repeat it, and no choice has a defensible basis
     (step 6; see also chance levels, under "Record the attempt").
   - `data_unreadable` and `too_large`.
   - `dataset_missing`: the claim rests on one of the paper's datasets that
     this attempt could not use; the record lists it under
     `missing_datasets`.
   - `not_runnable`: the paper's method cannot be run here, because its
     software cannot be installed in a locked environment or it cannot run
     within the time limit. Say what was tried. For an outside input that is
     public but slow to fetch, use this only when the notebook itself shows
     the fetch does not fit the limit; otherwise test the claim.
   - `other`: say what, for example too few units under the claim's own rule.

[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln "Round 3\|round 3" attempts/*.yaml | head -5; f=$(grep -ln "Round 3" attempts/*.yaml | head -1); grep -n -B4 -A14 "Round 3" $f | head -60; grep -n "proposed" -B3 -A12 schemas/attempt*.json | head -60
```

```
attempts/aimon-2019-01.yaml
attempts/aksenov-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/andrews-2024-01.yaml
attempts/arsenault-2019-01.yaml
810-      0.251225.2239 is the dandiset's only published version and the finding was not looked for in another.
811-- date: '2026-12-10'
812-  kind: agent
813-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
814:  reviewed: Round 3. The one proposed change of outcome, on lfp-delta-exceeds-chance, with the analysis
815-    behind it in lfp_aksenov_2026.ipynb (cells 16 to 20, finding-lfp-po2-pairing), the claims file and
816-    this record. Nothing else was reviewed. The verifier found nothing in the claims file entry for this
817-    claim that misreads the paper. Its report is transcripts/aksenov-2026/verifier-3-report.md.
818-  results:
819-  - claim: lfp-delta-exceeds-chance
820-    agrees: true
821-    outcome: reproduced
822-    reason: 'Under L-b all three criterion values are within tolerance. The recorded count is 16 against
823-      16 +/- 1.6, the surrogate mean is 5.47 against 5.95 +/- 2.46, and the MAP is 0.1272 against 0.1384
824-      +/- 0.0572. The binomial p is 4.1e-5, below 0.05/7 (lfp cell 17; claim output in lfp cell 20). No
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import json, textwrap, yaml
def sub(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:80]); return t.replace(a, b)
# notebook
p='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=json.load(open(p))
BODY = ("The claim is judged on the one reading on which the two other claims of Figure 4C are judged (mean over spheres in the deposited clusters, log RDM, same blocks, Pearson). "
 "There r grows from blocks 1-2 to 5-6 in both regions, 0.125 to 0.472 in the left STG and 0.303 to 0.411 in the left IFG, which the criterion calls reproduced. "
 "This means that the direction matches, not that an increase is shown. The bootstrap 95% interval of the change is -0.11 to +0.75 in the STG and -0.31 to +0.47 in the IFG. The paper gives no test of the change and the criterion asks for none. "
 "The IFG depends on the reading, so the outcome rests on the choice. In the left STG r grows in 47 of 48 readings, in the left IFG in 34, and in both regions in 34. "
 "In the IFG the adopted reading with Spearman's in place of Pearson's r gives a fall (0.368 to 0.314); with all blocks Spearman's rises too (0.358 to 0.437). On 9 mm spheres with the raw RDM and the same blocks Pearson's r falls (0.404 to 0.377). "
 "With one RDM from the deposited cluster it hardly changes (0.076 to 0.085). In the whole AAL2 regions, which were not chosen on these data, r grows in both under all 16 readings.")
c=nb['cells'][140]; assert ''.join(c['source']).startswith('**Result: partially reproduced.** This is the outcome verified')
c['source']=["**Result: reproduced.** "+BODY+" The outcome was partially reproduced until the third round of verification, by a rule over all readings that the criterion does not contain."]
c=nb['cells'][166]; s=''.join(c['source'])
s=sub(s,'18 are reproduced, 11 partially reproduced and 10 not','19 are reproduced, 10 partially reproduced and 10 not')
s=sub(s,'For one claim, fig4c-ii-correlation-grows, a change to reproduced is proposed and\nwaits for a third round of verification.','For fig4c-ii-correlation-grows, reproduced means that the\ndirection matches; the growth is not statistically established, and in the left IFG it depends on the reading.')
s=sub(s,'partially reproduced (assumption; reproduced proposed)','reproduced (assumption)')
c['source']=s.splitlines(keepends=True)
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
# README
p='entries/feng-2021/README.md'; t=open(p).read()
t=sub(t,'in II learners grows over training | Partially reproduced (assumption) |','in II learners grows over training | Reproduced (assumption) |')
t=sub(t,'For the growth of the correlation in II learners a change to\nreproduced is proposed and waits for a third round of verification.','For the growth of the correlation in II learners,\nreproduced means that the direction matches: the growth is not statistically established, and in the left IFG it depends on the reading.')
open(p,'w').write(t)
# record
p='attempts/feng-2021-01.yaml'; t=open(p).read()
a=t.index('- claim: fig4c-ii-correlation-grows\n  outcome:'); b=t.index('- claim: fig4c-rb-no-brain-behaviour\n  outcome:')
o=t[a:b]
o=sub(o,'  outcome: partially_reproduced\n','  outcome: reproduced\n')
def wrap(s, first, ind): return textwrap.fill(s, 108, initial_indent=first, subsequent_indent=ind, break_long_words=False, break_on_hyphens=False)
q=o.index("fig4c-ii-correlation-grows, question") if "fig4c-ii-correlation-grows, question" in o else None
n0=o.index("  notes: '"); n1=o.index('  deviations:\n')
notes=BODY+" Question for the authors, are the ROI fits one RDM per region or the mean of the searchlight map, in which voxels, over which blocks is accuracy taken, and which coefficient is reported?"
assert ': ' not in notes
o=o[:n0]+wrap(notes,'  notes: ','    ')+'\n'+o[n1:]
d0=o.index('The RB claim is judged on the same one. This claim is not.'); d1=o.index('  - Assumed as regions')
ds=o.rindex('  - Both readings',0,d0)
dev=("Both readings of O10 are shown and differ. The criterion of the II claim takes any one combination of readings, and the one that supports it is the mean over spheres (a) with the log RDM, the same blocks and Pearson's r. "
 "The RB claim is judged on the same one, and so is this claim. Its criterion takes the correlations of the II claim and does not say which reading to use when they disagree, as they do in the left IFG, so the shared one is assumed. "
 "One neural RDM per region (b), which the Methods (stRSA, paragraph 3) describe, is shown.")
o=o[:ds]+wrap(dev,'  - ','    ')+'\n'+o[d1:]
o=o[:o.index('  proposed:\n')]
t=t[:a]+o+t[b:]
R=("Yes. In the reading used for the other two Figure 4C claims, r is higher for blocks 5-6 than for blocks 1-2 in both regions: L.STG 0.125→0.472, L.IFGtri 0.303→0.411 (cells 135, 138 and 139). The criterion asks for nothing more. "
 "Its partial grade is for growth in one region, not for disagreement between readings. The current partial outcome therefore uses a rule that the criterion does not contain. The criterion does not say which reading to use when they disagree. Using the same one for all three linked claims is the most consistent choice, and `assumed: true` should stay. "
 "I accepted partially reproduced in rounds 1 and 2. I now prefer reproduced, because the criterion gives no basis for the mixed rule. "
 "The growth is not statistically established. \"Reproduced\" means that the direction matches, not that an increase was shown. L.IFGtri depends on the reading. r falls there in 14 of 48 readings. One of them is the adopted reading with Spearman's in place of Pearson's r (0.368→0.314).")
R=R[5:]
V=wrap("Round 3. The one proposed change of outcome, on fig4c-ii-correlation-grows, with the analysis behind it in the executed notebook of the second revision (cells 126 to 140, 0-based), the claims file and this record. Nothing else was reviewed. The verifier recounted the readings from the printed correlations and read the bootstrap code, which it could not re-run. It found no misreading of the paper in the claim. docs/protocol.md was not among its materials, so it could not confirm the step the proposal cited. Its report is transcripts/feng-2021/verifier-3-report.md.",'  reviewed: ','    ')
S=("Applied. The outcome is now reproduced, still marked as resting on an assumption, and the proposal is removed. The conclusion, the Summary, the README and the notes say that the direction matches and the growth is not statistically established, and that the left IFG depends on the reading, with the Spearman result of the adopted reading. The third deviation now says that this claim is judged on the shared reading. "
 "The step the proposal cited is in docs/protocol.md (Author, step 1, item 6). It allows one reading to be adopted as an assumption when readings disagree.")
t=t.rstrip('\n')+"\n- date: '2027-01-01'\n  kind: agent\n  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)\n"+V+"\n  results:\n  - claim: fig4c-ii-correlation-grows\n    agrees: true\n    outcome: reproduced\n"+wrap(R.replace("'","''"),"    reason: '",'      ')+"'\n"+wrap(S,'    response: ','      ')+"\n"
open(p,'w').write(t)
r=yaml.safe_load(t); v=r['verifications'][-1]
from collections import Counter
print(len(r['verifications']),Counter(x['outcome'] for x in r['outcomes']),[x['claim'] for x in r['outcomes'] if 'proposed' in x]); assert v['results'][0]['reason']==R
E
/usr/bin/env python3 $TMPDIR/e.py && git diff --stat && git diff attempts entries/feng-2021/README.md; python tools/entry.py check entries/feng-2021
```

```
3 Counter({'reproduced': 19, 'not_reproduced': 10, 'partially_reproduced': 10}) []
 attempts/feng-2021-01.yaml                  | 81 +++++++++++++++++------------
 entries/feng-2021/README.md                 |  6 +--
 entries/feng-2021/reproduce_feng_2021.ipynb | 10 ++--
 3 files changed, 56 insertions(+), 41 deletions(-)
diff --git a/attempts/feng-2021-01.yaml b/attempts/feng-2021-01.yaml
index 3a96a097..4e899442 100644
--- a/attempts/feng-2021-01.yaml
+++ b/attempts/feng-2021-01.yaml
@@ -713,24 +713,24 @@ outcomes:
   - Pearson and Spearman correlations, and accuracy over the same two blocks or all blocks, are all shown
     (criterion).
 - claim: fig4c-ii-correlation-grows
-  outcome: partially_reproduced
+  outcome: reproduced
   notebook: reproduce_feng_2021.ipynb
   output: claim:fig4c-ii-correlation-grows
   assumed: true
-  notes: 'This is the outcome verified in round 2, and a change to reproduced is proposed for a third round.
-    In the one reading on which the two other claims of Figure 4C are judged (mean over spheres in the deposited
[... 122 more lines not kept]
```

**Agent**

The checks pass with 0 errors. Starting the full re-run.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/feng-2021 > $TMPDIR/run.log 2>&1; echo rc $?; tail -25 $TMPDIR/run.log; date -u
```

```
Fri Jan  1 09:30:27 UTC 2027
rc 0
Installed kernelspec registry-feng-2021 in executed/feng-2021/.venv/share/jupyter/kernels/registry-feng-2021
0 error(s)
pass  reproduce_feng_2021.ipynb  (1013 s)
Fri Jan  1 09:47:40 UTC 2027
```

**Agent**

The run passed. Next I'll check that the printed numbers still match the conclusions, since small drifts between runs happened before.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import json,re
nb=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb'))
out=lambda c:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
allout=' '.join(out(c) for c in nb['cells'])
print('errors',sum(o['output_type']=='error' for c in nb['cells'] for o in c.get('outputs',[])))
print(out(nb['cells'][138]).split('\n')[12]); print(out(nb['cells'][139]))
print([l for l in out(nb['cells'][135]).split('\n') if l.startswith('(a) dep, log RDM, same blocks, Pearson')])
nums=[float(x) for x in re.findall(r'\d+\.?\d*(?:e-?\d+)?',allout.replace(',',''))]
S=set(nums)
def ok(tok):
    v=float(tok); d=len(tok.split('.')[1]) if '.' in tok else 0
    return v in S or any(abs(round(n,d)-v)<1e-9 or abs(round(100*n,d)-v)<1e-9 for n in S)
prev=''
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='code': prev=out(c) if 'tags' not in c['metadata'] or True else prev
    elif s.startswith('**Result') or i in (165,166):
        bad=[t for t in re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?![\w.]*\d)',s.replace(',','')) if ('.' in t or float(t)>20) and not ok(t)]
        if bad: print(i,bad)
E
python3 $TMPDIR/c.py
```

```
errors 0
(a) dep, log RDM, same blocks, blocks 1-2 to 5-6: L.STG Pearson +0.128 to +0.473, Spearman +0.212 to +0.394; L.IFGtri Pearson +0.304 to +0.409, Spearman +0.368 to +0.308
48 readings: r grows in both regions in 31, in the left STG in 47, in the left IFG in 31, in neither in 1
  both regions, by fit: a 20 of 24; b 11 of 24
  both regions, by source: aal 16 of 16; dep 6 of 16; sph 9 of 16
  both regions, by RDM: log 18 of 24; raw 13 of 24
  both regions, by accuracy: all blocks 18 of 24; same blocks 13 of 24
  both regions, by r: Pearson 16 of 24; Spearman 15 of 24
  deposited clusters, log RDM, Pearson: both regions in 2 of 4
(a, mean over spheres) deposited cluster, log RDM, same blocks, Pearson, L.STG: change of r +0.345, bootstrap 95% interval -0.11 to +0.74, above 0 in 94% of samples (five seeds 92.8% to 93.6%)
(a, mean over spheres) deposited cluster, log RDM, same blocks, Pearson, L.IFGtri: change of r +0.105, bootstrap 95% interval -0.32 to +0.47, above 0 in 70% of samples (five seeds 69.7% to 70.5%)
(b, one RDM per region) deposited cluster, log RDM, same blocks, Pearson, L.STG: change of r +0.201, bootstrap 95% interval -0.27 to +0.61, above 0 in 80% of samples (five seeds 79.1% to 80.8%)
(b, one RDM per region) deposited cluster, log RDM, same blocks, Pearson, L.IFGtri: change of r -0.014, bootstrap 95% interval -0.49 to +0.47, above 0 in 47% of samples (five seeds 46.7% to 47.4%)

['(a) dep, log RDM, same blocks, Pearson: L.STG +0.128 (p 0.499), +0.137 (p 0.470), +0.473 (p 0.008); L.IFGtri +0.304 (p 0.102), +0.377 (p 0.040), +0.409 (p 0.025)']
38 ['6.34']
58 ['28.3']
77 ['0.854']
104 ['13395', '11630']
114 ['1852', '5321']
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/feng-2021; git status --short | grep -v '^??'; git diff entries/feng-2021/reproduce_feng_2021.ipynb | grep '^[+]' | grep -n "—\|rather"; git diff -U0 attempts entries/feng-2021/README.md | grep '^+' | grep -n "—\|rather"; grep -rl "Feng et al\|feng-2021" docs summaries README.md queue 2>/dev/null | head; date -u
```

```
0 error(s)
 M attempts/feng-2021-01.yaml
 M entries/feng-2021/README.md
 M entries/feng-2021/reproduce_feng_2021.ipynb
Fri Jan  1 09:48:03 UTC 2027
```

**Agent calls Bash**

```bash
cp -r executed/feng-2021/reproduce_feng_2021.ipynb $TMPDIR/run1.ipynb; grep -n "njit\|prange\|fastmath\|Pool\|thread\|float32\|astype" entries/feng-2021/imaging.py entries/feng-2021/groupstats.py | head -60; lscpu | grep "Model name"; grep -n "drift\|machine\|run to run\|between runs\|last digit\|runner" attempts/feng-2021-01.yaml entries/feng-2021/*.py entries/feng-2021/reproduce_feng_2021.ipynb | cut -c1-250; grep -n -i "machine\|CPU\|differs between runs\|nondetermin" transcripts/feng-2021/*report.md | cut -c1-300 | head
```

```
entries/feng-2021/imaging.py:27:from concurrent.futures import ThreadPoolExecutor
entries/feng-2021/imaging.py:31:from numba import njit
entries/feng-2021/imaging.py:40:@njit(cache=True, fastmath=True)
entries/feng-2021/imaging.py:43:    X, Y, Z = v.shape; o = np.zeros(len(c), np.float32)
entries/feng-2021/imaging.py:52:@njit(cache=True, fastmath=True)
entries/feng-2021/imaging.py:55:    X, Y, Z = v.shape; o = np.zeros(shape, np.float32); w = np.zeros((3, 4)); ix = np.zeros((3, 4), np.int64)
entries/feng-2021/imaging.py:81:@njit(cache=True, fastmath=True)
entries/feng-2021/imaging.py:84:    z = math.sqrt(3.)-2; o = (v*np.float32(216.)).astype(np.float32)
entries/feng-2021/imaging.py:86:        n = o.shape[ax]; a = o if ax == 0 else (o.transpose(1, 0, 2) if ax == 1 else o.transpose(2, 0, 1)); f = np.float32(z)
entries/feng-2021/imaging.py:87:        s = np.zeros(a.shape[1:], np.float32); w = 1.
entries/feng-2021/imaging.py:97:        g = np.float32(z/(z*z-1))
entries/feng-2021/imaging.py:104:@njit(cache=True, fastmath=True)
entries/feng-2021/imaging.py:109:        w = W[ax]; t = np.zeros(v.shape, np.float32); n = v.shape[ax]
entries/feng-2021/imaging.py:132:    W = np.exp(-.5*(np.arange(-R, R+1)[None]/np.maximum(np.broadcast_to(sg, 3), 1e-3)[:, None])**2).astype(np.float32); return fir(np.ascontiguousarray(v, np.float32), W/W.sum(1, keepdims=True), True)
entries/feng-2021/imaging.py:135:    g = np.indices(shape).reshape(3, -1).T.astype(np.float64)
entries/feng-2021/imaging.py:150:    fw = lambda v, a: smooth(v.astype(np.float32), 5/2.3548/np.linalg.norm(a[:3,:3], axis=0))
entries/feng-2021/imaging.py:153:    vox = np.argwhere(m).astype(float); x = ap(affs[0], vox); g = gr[m]; r0 = ref[m].astype(float)
entries/feng-2021/imaging.py:170:@njit(cache=True, fastmath=True)
entries/feng-2021/imaging.py:183:    f = ndi.gaussian_filter(np.where(b, e, 0), 6)/np.maximum(ndi.gaussian_filter(b.astype(float), 6), .05)
entries/feng-2021/imaging.py:184:    return np.where(ndi.binary_
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s.py <<'E'
import json,re,sys,yaml
nb=json.load(open(sys.argv[1]))
src=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb'))
out=lambda c:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
def S(t): return {float(x) for x in re.findall(r'\d+\.?\d*(?:e[-+]?\d+)?',re.sub(r'(?<=\d),(?=\d{3})','',t))}
def ok(tok,S):
    v=float(tok); d=len(tok.split('.')[1]) if '.' in tok else 0
    return any(abs(round(n,d)-v)<1e-9 or abs(round(100*n,d)-v)<1e-9 for n in S)
buf=''
NUM=r'(?<![\w.])\d+(?:\.\d+)?(?!\.?\d)(?!\w)'
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code': buf+=out(c); continue
    s=''.join(src['cells'][i]['source'])
    if s.startswith('**Result') or i==165:
        s2=re.sub(r'(?<=\d),(?=\d{3})','',s); n=S(buf)
        bad=[(m.group(),s2[max(0,m.start()-45):m.end()+15].replace('\n',' ')) for m in re.finditer(NUM,s2) if not ok(m.group(),n)]
        if bad: print('##',i); [print('   ',*b,sep=' | ') for b in bad]
        buf=''
E
python3 $TMPDIR/s.py executed/feng-2021/reproduce_feng_2021.ipynb
```

```
## 29
    | 0.001 | as wrong, the paper's value. It is below p = 0.001 under all four
## 38
    | 6.34 | 263 against 1185 ms over correct trials (F = 6.34, p = 0.012), a
    | 1219 | s agrees (p = 0.008). The paper's own means, 1219 and 1155 ms, i
    | 1155 | (p = 0.008). The paper's own means, 1219 and 1155 ms, include tr
## 45
    | 0.001 |  is F(5348) = 30.7 (30.2 with Fisher z), p < 0.001. This holds wi
    | 24.2 | responses kept (F = 33.1). The paper reports 24.2.
## 48
    | 0.070 | 104). The group F is larger than the paper's 0.070; the mean corr
## 58
    | 180 | e II strategies are the most frequent (86 of 180 against 58 RB 
    | 23.2 | but the chi-square is below the tolerance of 23.2 to 28.3; with 
    | 28.3 | chi-square is below the tolerance of 23.2 to 28.3; with the lege
## 61
    | 180 | the most frequent under every reading (84 of 180 with all model
    | 42 | minimum distance model, an II strategy, wins 42 RB learner blo
## 64
    | 0.05 | -0.170, p = 0.55). The first two hold at p < 0.05 under every re
[... 90 more lines not kept]
```

**Agent**

No error, but about 20 conclusions quote figures that moved in their last digits. I need to rule out any outcome having flipped, so I'm reading the affected claims' new outputs.

**Agent calls Bash**

```bash
cat > $TMPDIR/v.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); src=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb'))
out=lambda c:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i in range(a,b+1):
    c=nb['cells'][i]
    if c['cell_type']=='code': o=out(c); print(f'== out {i}',c['metadata'].get('tags','')); print(o[:9000])
    else:
        s=''.join(src['cells'][i]['source'])
        if s.startswith('**Result') or i==165: print(f'== MD {i}\n'+s)
E
R=executed/feng-2021/reproduce_feng_2021.ipynb
python3 $TMPDIR/v.py $R 70 98 | head -c 29000
```

```
== out 71 
participant-by-block cells without a correct or an incorrect trial: 0

== out 73 ['claim:figs4a-feedback-activation']
  II p 0.005, complete mask, regressor for no response clusters  5, voxels [2621, 1850, 787, 409, 340]; 7/7 L.IFG/MFG(317) R.IFG/MFG(687) L.IPL(235) R.IPL(111) insula(292) L.MTG(11) occipital(1805)
  II p 0.001, complete mask, regressor for no response clusters  7, voxels [1984, 629, 591, 436, 285]; 7/7 L.IFG/MFG(226) R.IFG/MFG(523) L.IPL(193) R.IPL(92) insula(237) L.MTG(4) occipital(1431)
  RB p 0.005, complete mask, regressor for no response clusters  5, voxels [3276, 2188, 1001, 635, 177]; 7/7 L.IFG/MFG(507) R.IFG/MFG(789) L.IPL(284) R.IPL(122) insula(372) L.MTG(8) occipital(1873)
  RB p 0.001, complete mask, regressor for no response clusters  9, voxels [2549, 601, 518, 481, 453]; 7/7 L.IFG/MFG(367) R.IFG/MFG(652) L.IPL(247) R.IPL(104) insula(299) L.MTG(5) occipital(1505)
  II p 0.005, complete mask, no response unmodelled clusters  6, voxels [2354, 875, 636, 598, 309]; 7/7 L.IFG/MFG(225) R.IFG/MFG(492) L.IPL(209) R.IPL(92) insula(219) L.MTG(10) occipital(1672)
  II p 0.001, complete mask, no response unmodelled clusters  8, voxels [1680, 485, 446, 253, 241]; 6/7 L.IFG/MFG(169) R.IFG/MFG(395) L.IPL(170) R.IPL(76) insula(180) occipital(1207)
  RB p 0.005, complete mask, no response unmodelled clusters  7, voxels [2876, 1463, 592, 506, 472]; 7/7 L.IFG/MFG(472) R.IFG/MFG(644) L.IPL(248) R.IPL(104) insula(275) L.MTG(5) occipital(1720)
  RB p 0.001, complete mask, no response unmodelled clusters 10, voxels [1230, 973, 865, 442, 434]; 7/7 L.IFG/MFG(343) R.IFG/MFG(484) L.IPL(229) R.IPL(82) insula(213) L.MTG(2) occipital(1387)
  II p 0.005, 54+ mask, regressor for no response clusters  5, voxels [5090, 2502, 1002, 660, 506]; 7/7 L.IFG/MFG(402) R.IFG/MFG(1019) L.IPL(319) R.IPL(202) insula(315) L.MTG(111) occipital(2873)
  II p 0.001, 54+ mask, regressor for no response clusters  6, voxels [3977, 1241, 743, 562, 539]; 7/7 L.IFG/MFG(285) R.IFG/MF
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 99 114 | head -c 29500
```

```
== out 100 ['claim:fig3c-direction-of-change']
regressor for no response, IFG 3 parts, caudate  6 minus 1 RB +0.537 (p 0.228), 6 minus 1 II -0.852 (p 0.050), slope RB +0.204 (p 0.005), slope II -0.120 (p 0.137)
regressor for no response, IFG 3 parts, putamen  6 minus 1 RB +1.930 (p 0.000), 6 minus 1 II +0.218 (p 0.596), slope RB +0.448 (p 0.000), slope II +0.122 (p 0.132)
regressor for no response, IFG 3 parts, IFG      6 minus 1 RB +0.207 (p 0.597), 6 minus 1 II -1.646 (p 0.001), slope RB +0.039 (p 0.608), slope II -0.321 (p 0.001)
regressor for no response, IFG 3 parts, IPL      6 minus 1 RB +0.575 (p 0.309), 6 minus 1 II -2.040 (p 0.003), slope RB +0.091 (p 0.396), slope II -0.443 (p 0.001)
regressor for no response, IFG 2 parts, caudate  6 minus 1 RB +0.537 (p 0.228), 6 minus 1 II -0.852 (p 0.050), slope RB +0.204 (p 0.005), slope II -0.120 (p 0.137)
regressor for no response, IFG 2 parts, putamen  6 minus 1 RB +1.930 (p 0.000), 6 minus 1 II +0.218 (p 0.596), slope RB +0.448 (p 0.000), slope II +0.122 (p 0.132)
regressor for no response, IFG 2 parts, IFG      6 minus 1 RB +0.366 (p 0.411), 6 minus 1 II -1.658 (p 0.002), slope RB +0.069 (p 0.417), slope II -0.323 (p 0.002)
regressor for no response, IFG 2 parts, IPL      6 minus 1 RB +0.575 (p 0.309), 6 minus 1 II -2.040 (p 0.003), slope RB +0.091 (p 0.396), slope II -0.443 (p 0.001)
no response unmodelled, IFG 3 parts, caudate  6 minus 1 RB +0.499 (p 0.211), 6 minus 1 II -0.971 (p 0.016), slope RB +0.184 (p 0.007), slope II -0.141 (p 0.045)
no response unmodelled, IFG 3 parts, putamen  6 minus 1 RB +1.596 (p 0.000), 6 minus 1 II -0.147 (p 0.675), slope RB +0.385 (p 0.000), slope II +0.053 (p 0.434)
no response unmodelled, IFG 3 parts, IFG      6 minus 1 RB +0.632 (p 0.108), 6 minus 1 II -1.481 (p 0.001), slope RB +0.085 (p 0.229), slope II -0.308 (p 0.000)
no response unmodelled, IFG 3 parts, IPL      6 minus 1 RB +1.178 (p 0.056), 6 minus 1 II -2.002 (p 0.003), slope RB +0.166 (p 0.125), slope II -0.446 (p 0.00
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 115 125 | head -c 29500
```

```
== out 116 
deposited main_effect_of_block: SPM{F}-filtered: u = 8.032, k = 60; F(1,232) at p 0.005 is 8.032; 1619 voxels
deposited main_effect_of_group: SPM{F}-filtered: u = 8.032, k = 60; F(1,232) at p 0.005 is 8.032; 6095 voxels
deposited group_by_block_interaction: SPM{F}-filtered: u = 8.032, k = 80; F(1,232) at p 0.005 is 8.032; 348 voxels
smoothness [5.07 5.4  5.49] voxels; extent for cluster FWER 0.05 at p 0.005: F(1,232) 234 voxels, F(4,232) 186
correlation over voxels of the group-effect F with the deposited map, inside it: 0.57 over 3401 voxels

== out 118 ['claim:fig4a-rsa-main-effect-block']
  log RDM, complete, subject factor, F(4), p 0.005 clusters  0, voxels []; 0/9 
  log RDM, complete, subject factor, linear F(1), p 0.005 clusters  1, voxels [546]; 4/9 L.IFG(8) L.MFG(26) L.PreCG(199) L.IPL(67)
  log RDM, complete, subject factor, F(4), p 0.001 clusters  0, voxels []; 0/9 
  log RDM, complete, subject factor, linear F(1), p 0.001 clusters  0, voxels []; 0/9 
  log RDM, complete, no subject, F(4), p 0.005 clusters  0, voxels []; 0/9 
  log RDM, complete, no subject, linear F(1), p 0.005 clusters  0, voxels []; 0/9 
  log RDM, complete, no subject, F(4), p 0.001 clusters  0, voxels []; 0/9 
  log RDM, complete, no subject, linear F(1), p 0.001 clusters  0, voxels []; 0/9 
    log RDM, complete, F(1) at the deposited extent 60 clusters  2, voxels [546, 64]; 4/9 L.IFG(8) L.MFG(26) L.PreCG(199) L.IPL(67)
        546 voxels, cluster p 0.0007, peak 20.14 at (-42, -1, 55) Precentral_L; overlap L.IFG(8) L.MFG(26) L.PreCG(199) L.IPL(67)
         64 voxels, cluster p 0.7295, peak 16.11 at (-3, 41, 49) Frontal_Sup_Medial_L
  raw RDM, complete, subject factor, F(4), p 0.005 clusters  1, voxels [204]; 3/9 L.IFG(8) L.MFG(41) L.PreCG(147)
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 126 143 | head -c 29500
```

```
== out 126 
dep L.STG: 260 voxels, centre [-54. -32.  16.]; participants with a fit 60; share of its voxels in the complete mask 0.84
sph L.STG: 123 voxels, centre [-60. -37.  13.]; participants with a fit 60; share of its voxels in the complete mask 0.80
aal L.STG: 665 voxels, centre [-53. -22.   6.]; participants with a fit 60; share of its voxels in the complete mask 0.83
dep L.IFGtri: 88 voxels, centre [-47.  18.   5.]; participants with a fit 60; share of its voxels in the complete mask 0.76
sph L.IFGtri: 123 voxels, centre [-48.  14.   7.]; participants with a fit 60; share of its voxels in the complete mask 0.74
aal L.IFGtri: 755 voxels, centre [-46.  29.  12.]; participants with a fit 60; share of its voxels in the complete mask 0.54

== out 128 ['claim:fig4b-rsa-profiles']
(b, one RDM per region) deposited clusters, log RDM, L.STG: slope II +0.0033, RB -0.0031 (group difference p = 0.092); II [0.004 0.004 0.009 0.006 0.02 ], RB [ 0.009  0.009  0.011  0.002 -0.003]
(b, one RDM per region) deposited clusters, log RDM, L.IFGtri: slope II +0.0076, RB -0.0023 (group difference p = 0.036); II [-0.008 -0.001  0.004  0.006  0.026], RB [ 0.007 -0.     0.007 -0.009  0.   ]
(b, one RDM per region) deposited clusters, raw RDM, L.STG: slope II +0.0012, RB -0.0028 (group difference p = 0.301); II [0.007 0.005 0.004 0.002 0.014], RB [ 0.009  0.008  0.01   0.002 -0.002]
(b, one RDM per region) deposited clusters, raw RDM, L.IFGtri: slope II +0.0072, RB -0.0017 (group difference p = 0.082); II [-0.007  0.001  0.008  0.004  0.028], RB [ 0.006  0.002  0.009 -0.006  0.001]
(b, one RDM per region) 9 mm spheres, log RDM, L.STG: slope II +0.0055, RB -0.0049 (group difference p = 0.032); II [-0.007 -0.005  0.002  0.01   0.013], RB [ 0.009  0.011  0.003 -0.    -0.009]
(b, one RDM per region) 9 mm spheres, log RDM, L.IFGtri: slope II +0.0062, RB -0.0016 (group difference p = 0.084); II [-0.012 -0.004  0.007 -0.005  0.019], RB [ 0.008  0.    -0.002  0.     0.   ]
(b, one RDM per regi
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 144 165 | head -c 29500
```

```
== out 145 
deposited Fig. 5A_stRSA_II_increasing_effect: SPM{T}-filtered: u = 2.610, k = 80; clusters [512, 512, 313, 271, 123, 104, 96]
deposited Fig. 6A_stRSA_RB_decreasing_effect: SPM{T}-filtered: u = 2.610, k = 60; clusters [225, 140, 83]
deposited Fig. 6B_stRSA_RB_Inverted-U_v1: SPM{T}-filtered: u = 2.610, k = 60; clusters [362, 275, 184, 156, 134, 106]
deposited Fig. 6C_stRSA_RB_increasing_effect: SPM{T}-filtered: u = 2.610, k = 60; clusters [306, 205, 131]
t(145) at p 0.005 is 2.610

== out 146 ['sanity']
Fig. 4A_stRSA_main_effect_of_block: 1619 voxels, 56% in the complete mask, 76% in the 54+ mask; here above p 0.005 in 20% of those covered; correlation of the two maps inside it 0.23
      603 voxels, peak F 28.40 at [-30 -37  67] Postcentral_L        covered 52% (54+ 76%); here mean F 7.73, largest 15.87
      325 voxels, peak F 23.96 at [ 42 -34  37] SupraMarginal_R      covered 34% (54+ 60%); here mean F 2.08, largest 9.97
      248 voxels, peak F 24.07 at [ 9 26 46] Frontal_Sup_Medial_R covered 76% (54+ 87%); here mean F 3.67, largest 14.03
      160 voxels, peak F 20.83 at [-39  38  28] Frontal_Mid_2_L      covered 64% (54+ 88%); here mean F 2.02, largest 4.99
      129 voxels, peak F 18.88 at [ -6 -40  25] Cingulate_Post_L     covered 82% (54+ 85%); here mean F 0.31, largest 1.56
       84 voxels, peak F 16.74 at [42 32 16] Frontal_Inf_Tri_R    covered 36% (54+ 63%); here mean F 2.46, largest 4.75
       70 voxels, peak F 13.80 at [-42  50 -11] OFClat_L             covered 73% (54+ 87%); here mean F 1.77, largest 6.68
Fig. 4A_stRSA_main_effect_of_group: 6095 voxels, 56% in the complete mask, 75% in the 54+ mask; here above p 0.005 in 28% of those covered; correlation of the two maps inside it 0.57
     5268 voxels, peak F 135.89 at [-30 -25  58] Precentral_L         covered 54% (54+ 74%); here mean F 16.52, largest 197.39
      562 voxels, peak F 33.79 at [ 18 -52 -11] Lingual_R            covered 73% (54+ 84%); here mean F 1.65, largest 11.35
      1
[... 299 more lines not kept]
```

**Agent**

No outcome flips: every deciding count and threshold holds. To explain the drift, I'll process one participant twice as is and once with compilation for a generic processor, all in parallel.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb'))
for i,c in enumerate(nb['cells'][:12]):
    if c['cell_type']=='code': print('==',i); print(''.join(c['source'])[:3500])
E
sed -n 343,420p entries/feng-2021/imaging.py; ls executed/feng-2021/.venv/bin | grep -i python; ls $TMPDIR
```

```
== 1
import math, os
for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"   # many small fits
import time, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from joblib import Parallel, delayed
from scipy import io as sio, ndimage as ndi, stats
import io, zlib
import behaviour as bh, ds003764 as ds, groupstats as gs, imaging as im
warnings.filterwarnings("ignore", category=RuntimeWarning); np.set_printoptions(legacy="1.25"); pd.set_option("display.width", 200, "display.max_columns", 40)
started = time.time(); snap = ds.Snapshot(); trials = ds.events(snap); sounds = ds.sounds(snap); S = ds.SUBJECTS
g = trials.groupby("sub").group.first()[S].values; GN = ["II", "RB"]
table = lambda col, d=trials: d.groupby(["sub", "block"])[col].mean().unstack().loc[S].values
print(f"{ds.DATASET} {ds.VERSION}: {len(snap.large)} large files matched to an S3 version by MD5 and size, among {snap.n_versions} versions; {len(snap.small)} small files from the tag; {time.time()-started:.0f} s")
== 3
print("participants per group:", dict(zip(GN, np.bincount(g))), "; trials", len(trials), "; trials per block", sorted(trials.groupby(["sub", "block"]).size().unique()), "; every sound once per block:", bool((trials.groupby(["sub", "block"]).item.nunique() == 40).all()))
info = snap.excel("sourcedata/Participant_info.xlsx"); print("Participant_info.xlsx:", info.shape, list(info.columns)); print(info.describe(include="all").T.iloc[:, :8].to_string())
x = snap.excel("sourcedata/Participants_behav.xlsx"); x.columns = [c.replace("subject code", "sub").replace("stim.", "") for c in x.columns]; x = x.sort_values(["sub", "block", "stim_onset"]).reset_index(drop=True)
print("events.tsv against Participants_behav.xlsx: largest onset difference %.1e s, items equal %s, responses equal %s, RT difference %.1e ms" % (abs(x.stim_onset-trials.onset).max(), (x.item == trials.item).all(), (x.RESP.fillna(0) == trials.resp).all(), abs(x.RT-trials.rt).max()))
a 
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 142 142 | tail -14; python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 158 165 | grep -v "voxels \[\]; 0/" | head -c 14000; python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 97 98 | tail -14; python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 36 64 | head -c 12000
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/243ad054-7296-4e3c-8d19-3114ac07cd88/tool-results/b8e13lqx3.txt

Preview (first 2KB):
(a) sph, log RDM, all blocks, Spearman: L.STG -0.115 (p 0.546), +0.241 (p 0.199), +0.007 (p 0.972); L.IFGtri +0.029 (p 0.878), +0.223 (p 0.236), +0.153 (p 0.419)
(a) sph, raw RDM, same blocks, Pearson: L.STG -0.240 (p 0.201), +0.080 (p 0.675), -0.037 (p 0.845); L.IFGtri -0.131 (p 0.492), +0.235 (p 0.211), +0.115 (p 0.544)
(a) sph, raw RDM, same blocks, Spearman: L.STG -0.220 (p 0.242), +0.001 (p 0.995), -0.015 (p 0.936); L.IFGtri -0.135 (p 0.478), +0.055 (p 0.773), +0.071 (p 0.711)
(a) sph, raw RDM, all blocks, Pearson: L.STG -0.133 (p 0.485), +0.260 (p 0.166), -0.021 (p 0.912); L.IFGtri -0.030 (p 0.875), +0.248 (p 0.187), +0.173 (p 0.360)
(a) sph, raw RDM, all blocks, Spearman: L.STG -0.149 (p 0.431), +0.160 (p 0.398), -0.057 (p 0.763); L.IFGtri -0.067 (p 0.726), +0.112 (p 0.556), +0.088 (p 0.644)
(a) aal, log RDM, same blocks, Pearson: L.STG -0.076 (p 0.689), -0.167 (p 0.379), -0.053 (p 0.783); L.IFGtri +0.035 (p 0.853), +0.362 (p 0.049), +0.304 (p 0.102)
(a) aal, log RDM, same blocks, Spearman: L.STG +0.026 (p 0.891), -0.199 (p 0.292), -0.108 (p 0.569); L.IFGtri +0.030 (p 0.877), +0.266 (p 0.156), +0.143 (p 0.450)
(a) aal, log RDM, all blocks, Pearson: L.STG -0.133 (p 0.483), -0.007 (p 0.972), -0.010 (p 0.957); L.IFGtri +0.199 (p 0.292), +0.305 (p 0.101), +0.367 (p 0.046)
(a) aal, log RDM, all blocks, Spearman: L.STG -0.064 (p 0.736), -0.059 (p 0.756), -0.113 (p 0.553); L.IFGtri +0.172 (p 0.363), +0.254 (p 0.176), +0.161 (p 0.397)
(a) aal, raw RDM, same blocks, Pearson: L.STG -0.088 (p 0.645), -0.146 (p 0.440), -0.086 (p 0.651); L.IFGtri +0.016 (p 0.934), +0.311 (p 0.095), +0.282 (p 0.131)
(a) aal, raw RDM, same blocks, Spearman: L.STG -0.023 (p 0.905), -0.229 (p 0.223), -0.129 (p 0.498); L.IFGtri +0.006 (p 0.976), +0.256 (p 0.173), 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,470p entries/feng-2021/imaging.py
mkdir -p $TMPDIR/det; cat > $TMPDIR/one.py <<'E'
import sys,os,time
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/feng-2021'); sys.dont_write_bytecode=True
import numpy as np, pickle
import ds003764 as ds, imaging as im
snap=ds.Snapshot(); tr=ds.events(snap); so=ds.sounds(snap); prep=im.prepare(snap,tr,so)
import inspect
t=time.time(); n,res=None,None
S=ds.SUBJECTS; s=S[int(sys.argv[2])]
# run the same worker on one participant
tp,*rest=prep
import types
sub=im.all_subjects
ds.SUBJECTS=[s]
src=inspect.getsource(sub); print(src)
E
ls ~/.cache 2>/dev/null; cat tools/entry.py | sed -n 640,690p
```

```
tp = template(); tp["lab"], tp["laba"], names = aal2(); number = {v: k for k, v in names.items()}; tp["names"] = names
    tp["rois"] = [[number[f"{r}_{h}"] for r in R for h in "LR"] for R in (["Heschl", "Temporal_Sup"], ["Calcarine", "Occipital_Mid", "Occipital_Inf"])]   # for the clock check
    tp["br"] = np.flatnonzero(tp["bm"] > .4)
    D, a, _ = snap.brain_map("Fig. 4A_stRSA_group_by_block_interaction"); assert D.shape == GSH and np.allclose(a, GA)
    lab, _ = ndi.label(D > 0, ndi.generate_binary_structure(3, 2)); q = np.argwhere(lab > 0); tp["regions"] = {}
    for k, p in PEAKS.items():
        near = q[((ap(GA, q.astype(float))-p)**2).sum(1).argmin()]; tp["regions"]["dep", k] = lab == lab[tuple(near)]
        tp["regions"]["sph", k] = (((GX3-p)**2).sum(1) <= 81.1).reshape(GSH)
        q3 = np.round(ap(np.linalg.inv(tp["laba"]), GX3)).astype(int); ok = ((q3 >= 0) & (q3 < tp["lab"].shape)).all(1); f = np.zeros(len(q3), int); f[ok] = tp["lab"][tuple(q3[ok].T)]
        tp["regions"]["aal", k] = (f == number[{"L.STG": "Temporal_Sup_L", "L.IFGtri": "Frontal_Inf_Tri_L"}[k]]).reshape(GSH)
    rdm = {g: {n: ranked(perceptual_rdm(sounds[g], n == "log")) for n in ("log", "raw")} for g in (0, 1)}
    for g in (0, 1):
        for n in ("log", "raw"): two = pd.concat([sounds[g]]*2, ignore_index=True); rdm[g][n+"80"] = ranked(perceptual_rdm(two, n == "log"))
    ev = {s: [dict(on=e.onset.values, fb=e.feedback.values, acc=e.acc.values, resp=e.resp.values, item=e.item.values) for _, e in d.groupby("block")] for s, d in trials.groupby("sub")}
    return tp, rdm, ev
def all_subjects(snap, trials, prepared, spacing=(), jobs=4):
    """subject() for all participants, `jobs` at a time. spacing: participants whose slice spacing is fitted too."""
    from joblib import Parallel, delayed
    tp, rdm, ev = prepared; group = trials.groupby("sub").group.first(); S = list(ev)
    return S, Parallel(jobs)(delayed(subject)(s, snap.links(s), ev[s], rdm[group[s]], tp, zs=s in spacing) for
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/det; W= mkdir -p mod; cp $W/entries/feng-2021/*.py mod/
cat > one.py <<'E'
import sys,os,time,pickle
sys.path.insert(0,sys.argv[1]); sys.dont_write_bytecode=True
import numpy as np, ds003764 as ds, imaging as im
snap=ds.Snapshot(); tr=ds.events(snap); so=ds.sounds(snap); tp,rdm,ev=im.prepare(snap,tr,so)
s=ds.SUBJECTS[1]; g=tr.groupby("sub").group.first(); t=time.time()
r=im.subject(s,snap.links(s),ev[s],rdm[g[s]],tp); pickle.dump({k:r[k] for k in ("rs","fit","beta","nvox","q","nmi")},open(sys.argv[2],"wb")); print(sys.argv[2],r["nvox"],round(time.time()-t),"s")
E
PY=$W/executed/feng-2021/.venv/bin/python; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
(NUMBA_CACHE_DIR=$PWD/c1 timeout 600 $PY one.py mod a.pkl)& (NUMBA_CACHE_DIR=$PWD/c2 timeout 600 $PY one.py mod b.pkl)& (NUMBA_CACHE_DIR=$PWD/c3 NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES= OPENBLAS_CORETYPE=Haswell timeout 600 $PY one.py mod h.pkl)& wait
$PY -c "
import pickle,numpy as np
a,b,h=(pickle.load(open(f,'rb')) for f in ('a.pkl','b.pkl','h.pkl'))
for n,x in (('same again',b),('haswell',h)):
    print(n,'maps identical',np.array_equal(a['rs'],x['rs'],equal_nan=True),'max diff',np.nanmax(abs(a['rs']-x['rs'])),'nvox',a['nvox'],x['nvox'])
    for k in a['fit']: print('  ',k,'max diff of fit %.4f'%np.nanmax(abs(a['fit'][k]-x['fit'][k])))
"; cd $W; date -u
```

```
h.pkl 20370 33 s
b.pkl 20370 43 s
a.pkl 20370 43 s
same again maps identical True max diff 0.0 nvox 20370 20370
   ('dep', 'L.STG') max diff of fit 0.0000
   ('sph', 'L.STG') max diff of fit 0.0000
   ('aal', 'L.STG') max diff of fit 0.0000
   ('dep', 'L.IFGtri') max diff of fit 0.0000
   ('sph', 'L.IFGtri') max diff of fit 0.0000
   ('aal', 'L.IFGtri') max diff of fit 0.0000
haswell maps identical False max diff 4.596263e-05 nvox 20370 20370
   ('dep', 'L.STG') max diff of fit 0.0000
   ('sph', 'L.STG') max diff of fit 0.0000
   ('aal', 'L.STG') max diff of fit 0.0000
   ('dep', 'L.IFGtri') max diff of fit 0.0000
   ('sph', 'L.IFGtri') max diff of fit 0.0000
   ('aal', 'L.IFGtri') max diff of fit 0.0000
Fri Jan  1 09:49:42 UTC 2027
```

**Agent calls Bash**

```bash
V="python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb"
python3 - <<'E'
import json
nb=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb')); out=lambda i:''.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[])).split('\n')
for i in (118,158,161): print(i); print('\n'.join(l for l in out(i) if 'permutation' in l or 'flipped' in l or 'largest' in l or 'null' in l))
print('\n'.join(out(158)[:12])); print('\n'.join(l[:230] for l in out(164)))
print('\n'.join(l for l in out(161) if '/3 ' in l and '0/3' not in l))
for i in range(30,64):
    if nb['cells'][i]['cell_type']=='code':
        for l in out(i):
            if '6.34' in l or '6.33' in l or '6.35' in l or 'minimum' in l.lower(): print(i,l[:250])
E
$V 147 147; $V 158 162 | grep '^\*\*'
grep -n "6.34" attempts/feng-2021-01.yaml
cat > $TMPDIR/r.py <<'E'
# numbers in the record's notes, measured and deviations that the claim's own outputs do not print
import json,re,yaml
exec(open('/dev/null').read())
nb=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb')); r=yaml.safe_load(open('attempts/feng-2021-01.yaml'))
out=lambda c:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
own={}; buf=''
for c in nb['cells']:
    if c['cell_type']!='code': continue
    buf+=out(c); t=[x for x in c['metadata'].get('tags',[]) if x.startswith('claim:')]
    for x in t: own[x[6:]]=own.get(x[6:],'')+buf
    if t: buf=''
cl=lambda s: re.sub(r'(?<=\d),(?=\d{3})','',s)
def ok(tok,S):
    v=float(tok); d=len(tok.split('.')[1]) if '.' in tok else 0
    return any(abs(round(n,d)-v)<1e-9 or abs(round(100*n,d)-v)<1e-9 for n in S)
for o in r['outcomes']:
    S={float(x) for x in re.findall(r'\d+\.?\d*(?:e[-+]?\d+)?',cl(own[o['claim']]))}
    txt=cl(o.get('notes','')); bad=[txt[max(0,m.start()-40):m.end()+12] for m in re.finditer(r'(?<![\w.])\d+(?:\.\d+)?(?!\.?\d)(?!\w)',txt) if not ok(m.group(),S)]
    mb=[m for m in o.get('measured',[]) if isinstance(m,(int,float)) and not ok(repr(abs(m)),S)]
    if bad or mb: print('##',o['claim'],'measured:',mb); [print('   ',b) for b in bad]
E
python3 $TMPDIR/r.py
```

```
Exit code 1
118
  permutation: extent for FWER 0.05 669 voxels (five seeds 542 to 809), random-field theory 234; null datasets with a cluster that random-field theory passes 27.2% (five seeds 23.2% to 27.2%); that reaches the deposited extent of 60 voxels 79%
  linear F(1) at the permutation extent 669    clusters  0, voxels []; 0/9 
158
    extent needed for FWER 0.05: 281 voxels; largest t 3.86
    extent needed for FWER 0.05: 281 voxels; largest t 3.29
    extent needed for FWER 0.05: 281 voxels; largest t 3.33
  permutation: extent for FWER 0.05 286 voxels (five seeds 248 to 303), random-field theory 281; null datasets with a cluster that random-field theory passes 5.0% (five seeds 3.6% to 5.2%); that reaches the deposited extent of 60 voxels 30%
  log RDM, complete, one group, permutation extent 286 clusters  0, voxels []; 0/5 
161
    extent needed for FWER 0.05: 281 voxels; largest t 4.11
  permutation: extent for FWER 0.05 289 voxels (five seeds 255 to 350), random-field theory 281; null datasets with a cluster that random-field theory passes 5.2% (five seeds 4.0% to 7.2%); that reaches the deposited extent of 60 voxels 38%
  log RDM, complete, one group, permutation extent 289 clusters  0, voxels []; 0/3 
  log RDM, complete, one group, p 0.005        clusters  0, voxels []; 0/5 
  log RDM, complete, one group, p 0.001        clusters  0, voxels []; 0/5 
    same, at the deposited extent 60           clusters  4, voxels [99, 73, 69, 63]; 2/5 R.PreCGv(85) R.ACC(34)
    extent needed for FWER 0.05: 281 voxels; largest t 3.86
         99 voxels, cluster p 0.5451, peak 3.30 at (51, -4, 49) Precentral_R; overlap R.PreCGv(85)
         73 voxels, cluster p 0.7273, peak 3.51 at (-39, 41, -14) OFClat_L
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/feng-2021-01.yaml'))
for o in r['outcomes'][14:]: print('##',o['claim'],o.get('measured'));print(o['notes'])
for i,f in enumerate(r['findings'],1): print('F',i,f['kind'],f.get('about'),f['statement'][:700] if 'statement' in f else f)
E
```

```
## feedback-no-group-difference None
No cluster survives in either direction under any reading; the largest has 38 voxels (p = 0.854). RB learners have the larger extent, as the paper says: 1377 against 1063 active frontoparietal voxels at p < 0.001.
## figs4b-feedback-valence-striatum None
Correct feedback activates the left and right putamen and caudate more than incorrect feedback in both groups, at both thresholds, with both masks and both ways to model no response (4 of 4 each time). Only about a third of the putamen is inside the complete mask.
## feedback-valence-no-group-difference None
No cluster survives in either direction under any reading; the largest has 94 voxels (RB above II, p = 0.19).
## fig3b-feedback-group-by-block None
The outcome is decided by what the permutations leave of a line over the blocks, and two other readings taken alone would give other outcomes. The interaction F test with five degrees of freedom, which the criterion names, finds 3 of 9 regions (left PreCG, right MFG, left IPL), and 4 of 9 with the 54+ mask (3 when only participants with data are counted there, last section). That alone is below half and would be not reproduced. The deposited map is a contrast with one degree of freedom (its threshold of 8.001 is F(1,290) at p 0.005). A line over the blocks with a subject factor finds all nine at the random-field extent, which alone would be reproduced. But the line is this entry's choice and decides the count: the learning curve as weights also gives nine, late against early blocks five, and block 6 against 1 or block 1 against the rest three. The deposited F values do not identify the weights (the best ones correlate with them at 0.18). The line is also tested against an error pooled over the blocks, which is too small for it: with group labels permuted, 20% of null datasets have a cluster that passes. At the extent the permutations ask for (241 voxels) five of nine regions are left, which is partial. The five seeds give extents 
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/o.get('measured',\[\])/(o['measured'] if isinstance(o.get('measured'),list) else [o.get('measured')])/" $TMPDIR/r.py; python3 $TMPDIR/r.py | grep '^##.*\[[0-9]'
python3 - <<'E'
import json,re
nb=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb')); out=''.join(nb['cells'][164]['outputs'][0]['text']).split('\n')
L=[l for l in out if ' rows;' in l]; n=[list(map(int,re.findall(r'(\d+)',l.split(':',1)[1])))[0:] for l in L]
print([sum(x[i] for x in n) for i in range(3)])
k=''
for a,l in enumerate(out):
    if ' rows;' in l: k=l.split(':')[0]; print(l)
    if 'filled' in l and re.search(r'\d+/\d+',l).group()!=re.search(r'\d+/\d+',out[a+1]).group(): print('  ',l[:150]); print('  ',out[a+1][:150])
E
python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 164 165 | tail -6
grep -n "70%\|80%\|27%\|20 to\|234\|341\|547\|54+" entries/feng-2021/README.md; python3 $TMPDIR/v.py executed/feng-2021/reproduce_feng_2021.ipynb 144 149 | grep MD -A12; python3 - <<'E'
import json
nb=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and not s.startswith('**Result') and not s.startswith('### ') and i not in(166,165): print('--',i,s[:1800])
E
```

```
## fig4c-ii-brain-behaviour measured: [0.136, 0.472, 0.378, 0.411]
[284, 22, 5]
figs4a-feedback-activation: 8 rows; the number of surviving clusters or of regions changes in 2, the number of regions in 0
feedback-no-group-difference: 8 rows; the number of surviving clusters or of regions changes in 0, the number of regions in 0
figs4b-feedback-valence-striatum: 8 rows; the number of surviving clusters or of regions changes in 3, the number of regions in 0
feedback-valence-no-group-difference: 8 rows; the number of surviving clusters or of regions changes in 0, the number of regions in 0
fig3b-feedback-group-by-block: 32 rows; the number of surviving clusters or of regions changes in 3, the number of regions in 2
       filled   subject factor, F(5), p 0.005 clusters 5, voxels [298, 250, 168, 88, 83]; 4/9 L.PreCG(206) R.MFG(6) L.IPL(77) occipital(77)
       counted  subject factor, F(5), p 0.005 clusters 3, voxels [275, 222, 147]; 3/9 L.PreCG(183) R.MFG(5) L.IPL(71)
       filled   no subject factor, linear F(1), p 0.005 clusters 3, voxels [251, 174, 119]; 3/9 L.PreCG(173) R.MFG(1) L.putamen(9)
       counted  no subject factor, linear F(1), p 0.005 clusters 3, voxels [234, 159, 118]; 2/9 L.PreCG(163) L.putamen(9)
figs5a-sound-activation-ii: 2 rows; the number of surviving clusters or of regions changes in 0, the number of regions in 0
figs5b-sound-activation-decreases-ii: 8 rows; the number of surviving clusters or of regions changes in 0, the number of regions in 0
figs5cd-sound-activation-rb: 10 rows; the number of surviving clusters or of regions changes in 3, the number of regions in 0
sound-activation-no-group-difference: 8 rows; the number of surviving clusters or of regions changes in 3, the number of regions in 0
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
AttributeError: 'NoneType' object has no attribute 'group'
== MD 165
The filling matters little. Of the 42,203 voxels 71% have data from all 60 participants, and the mean is 59
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
nb=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb')); out=''.join(nb['cells'][164]['outputs'][0]['text']).split('\n')
def reg(l):
    m=re.search(r'\d+/\d+ ',l+' '); return m and m.group()
for a,l in enumerate(out):
    if ' rows;' in l and not l.endswith(' 0'): print(l)
    if 'filled ' in l and reg(l)!=reg(out[a+1]): print('  ',l[:190]); print('  ',out[a+1][:190])
    if 'figs5cd' in l: print('\n'.join(out[a:a+8]))
o=''.join(nb['cells'][155]['outputs'][0]['text']); 
o=''.join(nb['cells'][161]['outputs'][0]['text']).split('\n'); print('\n'.join(l for i,l in enumerate(o) if 'deposited extent' in l or ('one group, p 0.005' in l)))
E
sed -n 48,62p entries/feng-2021/README.md; grep -n "40%\|coverage\|80%\|last section" attempts/feng-2021-01.yaml | head -20
```

```
fig3b-feedback-group-by-block: 32 rows; the number of surviving clusters or of regions changes in 3, the number of regions in 2
       filled   subject factor, F(5), p 0.005 clusters 5, voxels [298, 250, 168, 88, 83]; 4/9 L.PreCG(206) R.MFG(6) L.IPL(77) occipital(77)
       counted  subject factor, F(5), p 0.005 clusters 3, voxels [275, 222, 147]; 3/9 L.PreCG(183) R.MFG(5) L.IPL(71)
       filled   no subject factor, linear F(1), p 0.005 clusters 3, voxels [251, 174, 119]; 3/9 L.PreCG(173) R.MFG(1) L.putamen(9)
       counted  no subject factor, linear F(1), p 0.005 clusters 3, voxels [234, 159, 118]; 2/9 L.PreCG(163) L.putamen(9)
figs5cd-sound-activation-rb: 10 rows; the number of surviving clusters or of regions changes in 3, the number of regions in 0
    filled   RB p 0.001, 54+ mask, sound clusters 2, voxels [11633, 187]; 15/15 L.IFG(566) R.IFG(435) L.insula(285) R.insula(157) L.PreCG(653) R.PreCG(569) L.PostCG(588) R.PostCG(472) L.IPL(459) R.IPL(17
    counted  RB p 0.001, 54+ counted mask, sound clusters 3, voxels [11458, 174, 57]; 15/15 L.IFG(558) R.IFG(427) L.insula(282) R.insula(157) L.PreCG(651) R.PreCG(566) L.PostCG(587) R.PostCG(470) L.IPL(4
    filled   54+, subject factor, falling line F(1), p 0.005 clusters 13, voxels [562, 445, 361, 248, 217]; 3/3 dmPFC(13) SMG(160) MTG(215)
    counted  54+ counted, subject factor, falling line F(1), p 0.005 clusters 12, voxels [547, 437, 359, 243, 211]; 3/3 dmPFC(13) SMG(155) MTG(197)
    filled   54+, subject factor, falling line F(1), p 0.001 clusters 13, voxels [231, 184, 169, 159, 105]; 3/3 dmPFC(13) SMG(72) MTG(71)
    counted  54+ counted, subject factor, falling line F(1), p 0.001 clusters 11, voxels [225, 183, 169, 156, 98]; 3/3 dmPFC(10) SMG(36) MTG(68)
sound-activation-no-group-difference: 8 rows; the number of surviving clusters or of regions changes in 3, the number of regions in 0
fig4a-rsa-main-effect-block: 18 rows; the number of surviving clusters or of regions changes in 3, the number of regions i
[... 50 more lines not kept]
```

**Agent**

All the changed values are in hand. Applying them to the notebook and the record together, with a note on repeatability.

**Agent calls Bash**

```bash
cat > $TMPDIR/u.py <<'E'
import json,re,textwrap,yaml
P={
'feedback-no-group-difference':[('38 voxels (p = 0.854)','39 voxels (p = 0.841)'),('1377 against 1063','1375 against 1062')],
'fig3b-feedback-group-by-block':[('183 to 296','184 to 296')],
'fig3c-roi-main-effect-block':[('q = 0.076','q = 0.075')],
'fig3c-roi-interaction':[('p = 0.046','p = 0.047'),('q = 0.155','q = 0.157')],
'fig3c-roi-no-group-effect':[('q 0.179','q 0.178')],
'fig3c-direction-of-change':[('0.121, p = 0.133','0.122, p = 0.132')],
'figs5a-sound-activation-ii':[('13,395','13,391'),('11,630','11,626')],
'figs5b-sound-activation-decreases-ii':[('128 voxels','126 voxels')],
'sound-activation-no-group-difference':[('1852','1857'),('99.4%','99.6%'),('5321','5319'),('32 voxels, p = 0.93','31 voxels, p = 0.94')],
'fig4a-rsa-main-effect-block':[('547','546'),('667','669'),('80% of null','79% of null')],
'fig4a-rsa-main-effect-group':[('(961 voxels','(962 voxels'),('123 of them','124 of them'),('134 in the left IPL','133 in the left IPL'),('17.6%','17.4%'),('422 voxels','420 voxels'),('75 voxels in the left PreCG and 22 in','76 voxels in the left PreCG and 23 in'),('2.2%','2.0%')],
'fig4a-rsa-interaction':[('75 and 14','74 and 15'),('717','721')],
'fig4b-rsa-profiles':[('+0.0032','+0.0033'),('+0.0077 and -0.0024','+0.0076 and -0.0023'),('+0.0008','+0.0007'),('+0.0038','+0.0040')],
'rsa-slope-ii-faster':[('21 voxels','23 voxels'),('97 voxels','98 voxels'),('the 200 that','the 196 that')],
'fig4c-ii-brain-behaviour':[('r = 0.472','r = 0.473'),('0.378','0.377'),('0.411','0.409'),('0.136','0.137'),('0.404, 0.504 and 0.491','0.403, 0.508 and 0.490'),('0.369','0.372')],
'fig4c-ii-correlation-grows':[('0.125 to 0.472','0.128 to 0.473'),('0.303 to 0.411','0.304 to 0.409'),('+0.75','+0.74'),('-0.31','-0.32'),
  ('in the left IFG in 34, and in both regions in 34.','in the left IFG in 31, and in both regions in 31. In the run that the third round of verification reviewed both counts were 34; the other three are readings with one RDM from the deposited cluster, where r in the IFG hardly changes and the sign of its change turned.'),
  ('0.368 to 0.314','0.368 to 0.308'),('0.358 to 0.437','0.358 to 0.436'),('0.404 to 0.377','0.405 to 0.375'),('With one RDM from the deposited cluster it hardly changes (0.076 to 0.085).','With one RDM from the deposited cluster, log RDM, same blocks and Pearson\'s r it falls slightly (0.086 to 0.072).')],
'fig4c-rb-no-brain-behaviour':[('r = 0.427, p = 0.019','r = 0.429, p = 0.018'),('the 0.378','the 0.377'),
  ('is negative and at the threshold (r = -0.371, p = 0.044). Without that value this reading would support the claim, so','is negative and at the threshold (r = -0.359, p = 0.051; it was p = 0.044 in the run that the third round of verification reviewed). With it above 0.05 this reading supports the claim, so'),
  ('0.363 (p = 0.048)','0.362 (p = 0.049)'),('0.269 (p = 0.150)','0.271 (p = 0.148)')],
'fig5a-ii-increasing':[('3.44','3.43'),(', where five regions become four when only participants with data are counted, last section)',')')],
'fig6a-rb-decreasing':[('0.397','0.398'),('11 voxels','10 voxels')],
'fig6b-rb-inverted-u':[('276','286'),('0.56 and 0.74','0.55 and 0.76')],
'fig6c-rb-increasing':[('(one when only participants with data are counted, last section)','(also when only participants with data are counted, last section)')],
}
def ap(s,ps):
    for a,b in ps:
        assert a in s,(a,s[:100]); s=s.replace(a,b)
    return s
p='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=json.load(open(p)); cur=None; done=set()
for c in nb['cells']:
    s=''.join(c['source'])
    if c['cell_type']!='markdown': continue
    if s.startswith('### '): cur=s.split('\n')[0][4:]
    if s.startswith('**Result') and cur in P: c['source']=ap(s,P[cur]).splitlines(keepends=True); done.add(cur)
assert done==set(P),set(P)-done
def ed(i,ps): nb['cells'][i]['source']=ap(''.join(nb['cells'][i]['source']),ps).splitlines(keepends=True)
ed(0,[('\n\nClaims. All 39',"""

Repeatability. Two runs on one machine give the same numbers. The compiled code of `imaging.py` depends on the processor, so a run on
another machine can move late digits, and counts near a threshold with them. The last two runs differ in this way, and no outcome
changes. The conclusions give the numbers of the last one.

Claims. All 39""")])
ed(147,[('(40%)','(41%)')])
ed(165,[('42,203','42,197'),('26 change','22 change'),('and 7 in the number','and 5 in the number'),
 (', the increasing pattern of Figure 5A\ngoes from 5 to 4 of 7 in one, and Figures 6B and 6C each lose a region in one row at the deposited extent of 60 voxels. The three','.\nThe three'),
 ('13, 154 and 198 voxels at p 0.005 in place of 13, 159 and 216','13, 155 and 197 voxels at p 0.005 in place of 13, 160 and 215')])
ed(166,[('23 to 80%','23 to 79%')])
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
p='entries/feng-2021/README.md'; t=ap(open(p).read(),[('23 to 80%','23 to 79%'),('\n- `reproduce_feng_2021.ipynb`: the analysis',"""
Two runs on one machine give the same numbers. A run on another processor can move late digits; between the last two runs no outcome changed.

- `reproduce_feng_2021.ipynb`: the analysis""")]); open(p,'w').write(t)
p='attempts/feng-2021-01.yaml'; t=open(p).read(); rec={o['claim']:o for o in yaml.safe_load(t)['outcomes']}
for k,ps in P.items():
    a=t.index(f'- claim: {k}\n  outcome:'); i=t.index('\n  notes: ',a)+1; j=i+re.search(r'\n(?=  \w|- )',t[i:]).end()
    s=ap(rec[k]['notes'],ps); q=': ' in s or s[0] in '\'"' or ' #' in s; v="'"+s.replace("'","''")+"'" if q else s
    w=textwrap.fill(v,106,initial_indent='  notes: ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)+'\n'
    t=t[:i]+w+t[j:]; 
t=ap(t,[('measured:\n  - 0.136\n  - 0.472\n  - 0.378\n  - 0.411\n','measured:\n  - 0.137\n  - 0.473\n  - 0.377\n  - 0.409\n'),('23 to 80% of null datasets made by','23 to 79% of null datasets made by')])
i=t.rindex('    response: Applied.'); R=' '.join(t[i+14:].split())
R+=" The final run was on another processor or machine state than the one the verifier read, and late digits moved. r now grows in both regions in 31 of 48 readings, where the verifier counted 34, and with one RDM per region in the left IFG it goes from 0.086 to 0.072, where it was 0.076 to 0.085. The adopted reading still grows in both (0.128 to 0.473 and 0.304 to 0.409), so the outcome stands. The numbers of the other conclusions were updated to this run, and no other outcome changes."
R=R.replace("The final run was on another processor or machine state than the one the verifier read, and late digits moved.","The final run differs in late digits from the one the verifier read. The compiled code depends on the processor; in a test on one participant two runs on this machine were identical, and compiling for another processor type moved the maps by up to 0.00005.")
t=t[:i]+textwrap.fill(R,106,initial_indent='    response: ',subsequent_indent='      ',break_long_words=False,break_on_hyphens=False)+'\n'
open(p,'w').write(t); r=yaml.safe_load(t)
for o in r['outcomes']:
    if o['claim'] in P: assert o['notes']==ap(rec[o['claim']]['notes'],P[o['claim']]),o['claim']
    else: assert o==rec[o['claim']]
print('ok',r['verifications'][-1]['results'][0]['response'])
E
python3 $TMPDIR/u.py && python tools/entry.py check entries/feng-2021; python3 $TMPDIR/s.py executed/feng-2021/reproduce_feng_2021.ipynb; git diff --stat; git diff | grep '^+' | grep -n "rather\|—"; date -u
```

**Agent calls Bash**

```bash
grep -n "26 change\|five to four\|0\.371\|34 of 48\|hardly" attempts/feng-2021-01.yaml | head; git diff attempts | grep '^-' | grep -v notes | head -5; python3 - <<'E'
import json
a=json.load(open('executed/feng-2021/reproduce_feng_2021.ipynb'));b=json.load(open('entries/feng-2021/reproduce_feng_2021.ipynb'))
print([i for i,(x,y) in enumerate(zip(a['cells'],b['cells'])) if x['cell_type']=='code' and ''.join(x['source'])!=''.join(y['source'])])
E
```

```
ok Applied. The outcome is now reproduced, still marked as resting on an assumption, and the proposal is removed. The conclusion, the Summary, the README and the notes say that the direction matches and the growth is not statistically established, and that the left IFG depends on the reading, with the Spearman result of the adopted reading. The third deviation now says that this claim is judged on the shared reading. The step the proposal cited is in docs/protocol.md (Author, step 1, item 6). It allows one reading to be adopted as an assumption when readings disagree. The final run differs in late digits from the one the verifier read. The compiled code depends on the processor; in a test on one participant two runs on this machine were identical, and compiling for another processor type moved the maps by up to 0.00005. r now grows in both regions in 31 of 48 readings, where the verifier counted 34, and with one RDM per region in the left IFG it goes from 0.086 to 0.072, where it was 0.076 to 0.085. The adopted reading still grows in both (0.128 to 0.473 and 0.304 to 0.409), so the outcome stands. The numbers of the other conclusions were updated to this run, and no other outcome changes.
0 error(s)
## 29
    | 0.001 | as wrong, the paper's value. It is below p = 0.001 under all four
## 38
    | 6.34 | 263 against 1185 ms over correct trials (F = 6.34, p = 0.012), a
    | 1219 | s agrees (p = 0.008). The paper's own means, 1219 and 1155 ms, i
    | 1155 | (p = 0.008). The paper's own means, 1219 and 1155 ms, include tr
## 45
    | 0.001 |  is F(5348) = 30.7 (30.2 with Fisher z), p < 0.001. This holds wi
    | 24.2 | responses kept (F = 33.1). The paper reports 24.2.
## 48
    | 0.070 | 104). The group F is larger than the paper's 0.070; the mean corr
## 58
    | 180 | e II strategies are the most frequent (86 of 180 against 58 RB 
    | 23.2 | but the chi-square is below the tolerance of 23.2 to 28.3; with 
    | 28.3 | chi-square is below the tolerance of 23.2 to 2
[... 20 more lines not kept]
```

```
733:    IFG hardly changes and the sign of its change turned. In the IFG the adopted reading with Spearman's
1329:      just below 0.05 (IFG, blocks 1-2, r = -0.371, p = 0.044). The conclusion says that it is at the threshold.
1551:      with a falling line. Of 284 rows, 26 change in clusters or regions, 7 of them in regions, and no outcome
1631:      (both regions in 34 of 48) and gives a bootstrap interval of the change. Corrected the sentence on Pearson
1640:      p 0.046 against -0.371, p 0.044; p 0.151 against 0.150.
1651:      One row of this claim changes, from five to four of seven regions, and the conclusion says so.
--- a/attempts/feng-2021-01.yaml
-    RB learners have the larger extent, as the paper says: 1377 against 1063 active frontoparietal voxels
-    at p < 0.001.'
-    taken alone would give other outcomes. The interaction F test with five degrees of freedom, which the
-    criterion names, finds 3 of 9 regions (left PreCG, right MFG, left IPL), and 4 of 9 with the 54+ mask
[]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/feng-2021/reproduce_feng_2021.ipynb'; nb=json.load(open(p)); s=''.join(nb['cells'][0]['source'])
a="The last two runs differ in this way, and no outcome\nchanges."; assert a in s
nb['cells'][0]['source']=s.replace(a,"The last two runs differ in late digits,\nmost likely for this reason, and no outcome changes.").splitlines(keepends=True)
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
python tools/entry.py all entries/feng-2021 > $TMPDIR/run2.log 2>&1; echo rc $?; tail -3 $TMPDIR/run2.log; date -u
python3 - <<'E'
import json,os,re
a,b=(json.load(open(p)) for p in (os.environ['TMPDIR']+'/run1.ipynb','executed/feng-2021/reproduce_feng_2021.ipynb'))
t=lambda c:''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
for i,(x,y) in enumerate(zip(a['cells'],b['cells'])):
    if t(x)!=t(y): print(i,[(p[:120],q[:120]) for p,q in zip(t(x).split('\n'),t(y).split('\n')) if p!=q][:4])
print('errors',sum(o['output_type']=='error' for c in b['cells'] for o in c.get('outputs',[])))
E
python tools/entry.py check entries/feng-2021; git status --short | grep -v '^??'
```

```
rc 0
Installed kernelspec registry-feng-2021 in executed/feng-2021/.venv/share/jupyter/kernels/registry-feng-2021
0 error(s)
pass  reproduce_feng_2021.ipynb  (983 s)
Fri Jan  1 10:08:01 UTC 2027
5 [('60 participants in 9.4 min; largest process 1.6 GB', 'executed/feng-2021/.venv/lib/python3.13/site-packages/joblib/externals'), ('  correlation of the normalized T1 with the template: 0.784 to 0.839', '  warnings.warn('), ('  normalized mutual information of EPI and T1: 1.11 to 1.15', '60 participants in 9.1 min; largest process 1.5 GB'), ('  largest coregistration rotation (degrees): 0.541 to 3.23', '  correlation of the normalized T1 with the template: 0.784 to 0.839')]
53 [('360 learner-by-block fits in each space, 21 to 40 answered trials each; 1.3 min', '360 learner-by-block fits in each space, 21 to 40 answered trials each; 1.0 min')]
164 [('notebook time 17 min', 'notebook time 16 min')]
errors 0
0 error(s)
 M attempts/feng-2021-01.yaml
 M entries/feng-2021/README.md
 M entries/feng-2021/reproduce_feng_2021.ipynb
```

**Agent**

Round 3 is recorded, and the one proposed change is applied. The full re-run passed in 16 minutes, and `tools/entry.py check` gives 0 errors. Nothing is committed or pushed.

**Outcome changed**
- `fig4c-ii-correlation-grows` goes from partially reproduced to **reproduced**. The verifier agreed. It stays marked as resting on an assumption, and `proposed` is removed.
- In the reading shared by the three Figure 4C claims, r grows from blocks 1-2 to blocks 5-6 in both regions: 0.128 to 0.473 in the left STG and 0.304 to 0.409 in the left IFG.
- The notebook, README and notes keep the verifier's limits. The direction matches, but the growth is not statistically established, and in the left IFG it depends on the reading.

**Proposals that stand:** none. The totals are now 19 reproduced, 10 partially reproduced and 10 not reproduced.

**Numbers that moved in the re-run**
- **What changed:** late digits differ from the run the verifier read, although no code changed. Every other outcome holds.
- **Effect on this claim:** r now grows in both regions in 31 of 48 readings, where the verifier counted 34. With one RDM per region, r in the left IFG now falls slightly (0.086 to 0.072) where it had risen slightly. The adopted reading is not affected, and my response in the record says all this.
- **Effect on `fig4c-rb-no-brain-behaviour`:** one correlation in the one-RDM reading moved from p = 0.044 to p = 0.051. That alternative reading now supports the paper's claim. The outcome stays not reproduced, because it is judged on the shared reading.
- **Likely cause:** the compiled code depends on the processor. Two runs on this machine gave identical results. In a test on one participant, compiling for another processor type shifted the maps slightly. I could not confirm that the earlier run used a different processor.
- **What I updated:** the conclusions, notes and measured values now match the final run. The notebook and README have a short note on repeatability.

## End of run

36 turns, 39 minutes, $2.48 at API prices, result: success.
