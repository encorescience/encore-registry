# millman-2020 · reconcile · run 48739301951

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "Repeat attempts" -A 80 docs/protocol.md | head -150; ls attempts | grep millman; ls entries/millman-2020 earlier-entry 2>&1
```

```
Fri Dec 11 08:00:50 UTC 2026
677:## Repeat attempts
678-
679-When a dataset changes after an attempt, for example after its owners fix
680-what an attempt found, or when the protocol changes, a new attempt tests the
681-dataset again. It is made blind: it is an attempt in its own right, not a
682-check of the one before it.
683-
684-- **Blind.** The author's runs (author, author-answers and each
685-  author-revise) see no earlier attempt on the dataset: not its record, entry,
686-  questions, transcripts or notes, and not the repository's history.
687-  `tools/blind.sh` takes them out of the checkout before each run and puts
688-  them back after it, and the run may not fetch the registry's website. The
689-  author keeps the claims file, unless the earlier attempt is deprecated and
690-  a reader wrote it again, and writes a new entry under the same name, a new
691-  notebook from scratch, and the record under the next number (`-02`). The
692-  verifiers see only this attempt, as always. Each finding is recorded as the
693-  attempt found it, with nothing about earlier attempts in its statement.
694-- **Reconcile.** Once the attempt is verified, a separate run, `reconcile`
695-  (`docs/agents/reconcile.md`), compares it with the attempt before it and
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la earlier-entry; cat docs/agents/reconcile.md 2>/dev/null | head -150; cat attempts/millman-2020-01.yaml
```

```
total 8
drwxr-xr-x  2 runner runner 4096 Dec 11 07:48 .
drwxr-xr-x 21 runner runner 4096 Dec 11 08:00 ..
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`, when the check shows the problem is gone;
   - `still_present`, when it is still there: add it to `{attempt}`'s findings with `f
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/millman-2020-02.yaml; c=$(git log -1 --format=%H -- attempts/millman-2020-01.yaml); echo $c; git show --stat $c | head; git ls-tree --name-only $c entries/millman-2020/
```

```
<persisted-output>
Output too large (69.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/77e4675f-f68d-4bfc-827e-510c47bf0a16/tool-results/b111x6a9w.txt

Preview (first 2KB):
schema_version: 3
id: millman-2020-02
datasets:
- archive: dandi
  id: 000039
  version: 0.230223.1216
  doi: 10.48324/dandi.000039/0.230223.1216
  relation: primary
paper: doi:10.7554/elife.55130
date: '2026-12-10'
entry: millman-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
c=$(git log -1 --format=%H -- attempts/millman-2020-01.yaml); echo $c; git ls-tree -r --name-only $c entries/millman-2020/; grep -n "^findings:" -A 200 attempts/millman-2020-02.yaml; grep -n "^reconciliation\|^[a-z_]*:" attempts/millman-2020-02.yaml
```

```
1ca1c6a9e1e6a32051bfb9e3fc3cebbb1c90ed4b
entries/millman-2020/README.md
entries/millman-2020/entry.yaml
entries/millman-2020/millman.py
entries/millman-2020/reproduce_millman_2020.ipynb
entries/millman-2020/requirements.in
entries/millman-2020/requirements.lock.txt
entries/millman-2020/ssn.py
entries/millman-2020/ssn_model.ipynb
479:findings:
480-- kind: metadata_error
481-  statement: 'The epoch table''s start_time and stop_time are described as seconds, but they hold frame indices
482-    of the imaging series: a 2 s trial spans 60 units, and the last stop (65,348 in a 65,605-frame session) is close
483-    to the frame count, while the imaging timestamps run from 6.9 to 2,183 s. Read as seconds, every trial falls
484-    after the end of the recording.'
485-  severity: minor
486-  notebook: reproduce_millman_2020.ipynb
487-  output: finding-epoch-units
488-  versions: &id001
489-  - 0.210902.2328
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
git log --oneline | head -20; echo; git log --oneline --follow -- attempts/millman-2020-01.yaml | head; git log --oneline -- entries/millman-2020 | head
```

```
1ca1c6a Agent run on millman-2020: author-revise-2 (success)

1ca1c6a Agent run on millman-2020: author-revise-2 (success)
1ca1c6a Agent run on millman-2020: author-revise-2 (success)
```

**Agent calls Bash**

```bash
git remote -v; git fetch --deepen=200 origin 2>&1 | tail -3; git log --oneline | wc -l; git log --oneline -- attempts/millman-2020-01.yaml | head -3
```

```
origin	https://github.com/encorescience/encore-registry (fetch)
origin	https://github.com/encorescience/encore-registry (push)
 * [new tag]                 v2026.10.0              -> v2026.10.0
 * [new tag]                 v2026.10.1              -> v2026.10.1
 * [new tag]                 v2026.10.2              -> v2026.10.2
6299
85f27750685 Agent run on millman-2020: author (failure)
```

**Agent calls Bash**

```bash
git log --format='%h %ad %s' --date=iso -- attempts/millman-2020-01.yaml | head; echo; git log --format='%h %ad %s' --date=iso -- entries/millman-2020 | head -20
```

```
85f27750685 2026-12-09 04:07:16 +0000 Agent run on millman-2020: author (failure)

1ca1c6a9e1e 2026-12-11 07:47:12 +0000 Agent run on millman-2020: author-revise-2 (success)
58098ab5e89 2026-12-11 03:37:21 +0000 Agent run on millman-2020: author-revise-1 (success)
00d2a28ff7c 2026-12-11 00:59:15 +0000 Agent run on millman-2020: author (success)
85f27750685 2026-12-09 04:07:16 +0000 Agent run on millman-2020: author (failure)
```

**Agent calls Bash**

```bash
c=85f27750685; git diff --stat $c HEAD -- attempts/millman-2020-01.yaml; git ls-tree -r --name-only $c entries/millman-2020/; for f in $(git ls-tree -r --name-only $c entries/millman-2020/); do mkdir -p earlier-entry/$(dirname ${f#entries/millman-2020/}); git show $c:$f > earlier-entry/${f#entries/millman-2020/}; done; ls -la earlier-entry; git status --short
```

```
entries/millman-2020/README.md
entries/millman-2020/entry.yaml
entries/millman-2020/millman.py
entries/millman-2020/reproduce_millman_2020.ipynb
entries/millman-2020/requirements.in
entries/millman-2020/requirements.lock.txt
entries/millman-2020/ssn_millman_2020.ipynb
total 260
drwxr-xr-x  2 runner runner   4096 Dec 11 08:06 .
drwxr-xr-x 21 runner runner   4096 Dec 11 08:06 ..
-rw-r--r--  1 runner runner   3588 Dec 11 08:06 README.md
-rw-r--r--  1 runner runner   1121 Dec 11 08:06 entry.yaml
-rw-r--r--  1 runner runner  30310 Dec 11 08:06 millman.py
-rw-r--r--  1 runner runner 101253 Dec 11 08:06 reproduce_millman_2020.ipynb
-rw-r--r--  1 runner runner     56 Dec 11 08:06 requirements.in
-rw-r--r--  1 runner runner  76844 Dec 11 08:06 requirements.lock.txt
-rw-r--r--  1 runner runner  28741 Dec 11 08:06 ssn_millman_2020.ipynb
 M tools/build_site.py
 M tools/runner/chain.sh
 M tools/site_assets/app.css
[... 13 more lines not kept]
```

**Agent**

Got the earlier entry from commit 85f2775 into `earlier-entry/`. Now the blind audit.

**Agent calls Bash**

```bash
tools/blind.sh audit millman-2020 2>&1 | head -80
```

```
transcripts/millman-2020/author-revise-1.md:118:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/millman-2020/author.md:52:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/millman-2020/author.md:138:Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
transcripts/millman-2020/author.md:151:**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
transcripts/millman-2020/author.md:203:" | head -110; git clone -q https://github.com/AllenInstitute/Contrast_Analysis.git ca && cd ca && git log --oneline | head
transcripts/millman-2020/author.md:3977:     runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/48650154319")),
```

**Agent calls Bash**

```bash
ls transcripts/millman-2020/; grep -n "millman-2020-01\|attempts/millman\|earlier attempt\|git log" transcripts/millman-2020/author*.md | head -20; sed -n 130,140p transcripts/millman-2020/author.md | cut -c1-200
```

```
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
transcripts/millman-2020/author-report.md:1:I finished steps 1 to 6. The entry is at `entries/millman-2020/` and the record at `attempts/millman-2020-02.yaml`. `entry.py check` reports 0 errors, `all` ran both notebooks, and the handover is in `executed/millman-2020/handover/`. I did not look at any earlier attempt and did not come across one.
transcripts/millman-2020/author-revise-1.md:169:ls attempts | grep millman; wc -l attempts/millman-2020-02.yaml entries/millman-2020/*; cat entries/millman-2020/entry.yaml; ls executed/millman-2020; cat transcripts/millman-2020/author-report.md
transcripts/millman-2020/author-revise-1.md:174:   509 attempts/millman-2020-02.yaml
transcripts/millman-2020/author-revise-1.md:199:cat attempts/millman-2020-02.yaml
transcripts/millman-2020/author-revise-1.md:1975:python -c "import yaml; print(yaml.__version__)"; grep -n "^verifications\|^findings\|^outcomes\|^inputs" attempts/millman-2020-02.yaml
transcripts/millman-2020/author-revise-1.md:1990:P = "attempts/millman-2020-02.yaml"
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
print(json.dumps(p.get('reconciliation'),indent=1)[:6000])
print(json.dumps(s.get('\$defs',s.get('definitions',{})).keys().__repr__()))
"
```

```
{
 "description": "A repeat attempt's comparison with the attempt before it, written by the reconcile step once this attempt, made blind, has been verified (docs/protocol.md, \"Repeat attempts\"). A finding of this attempt that no item of `findings` points at is new.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "earlier",
  "date",
  "blind",
  "findings"
 ],
 "properties": {
  "earlier": {
   "description": "The id of the attempt compared with.",
   "type": "string"
  },
  "date": {
   "type": "string",
   "format": "date"
  },
  "blind": {
[... 125 more lines not kept]
```

**Agent**

Now compare outcomes claim by claim.

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/millman-2020-01.yaml'));b=yaml.safe_load(open('attempts/millman-2020-02.yaml'))
A={o['claim']:o for o in a['outcomes']};B={o['claim']:o for o in b['outcomes']}
for k in A:
    if k in B:
        m='' if A[k]['outcome']==B[k]['outcome'] else '  <-- DIFF'
        print(k,A[k]['outcome'],B[k]['outcome'],m)
    else: print(k,'only earlier')
for k in B:
    if k not in A: print(k,'only new')
EOF
```

```
manifest-sessions reproduced reproduced 
fig2a-majority-responsive reproduced reproduced 
fig2b-vip-low-contrast-front-to-back not_reproduced not_reproduced 
fig2c-vip-greatest-bias not_reproduced not_reproduced 
fig2s1a-vip-bias-consistent not_reproduced not_reproduced 
fig2s1b-running-not-direction-selective reproduced reproduced 
fig2d-vip-suppressed-by-contrast reproduced reproduced 
fig2s2-vip-fluorescence-suppression reproduced reproduced 
fig2e-vip-low-sst-high reproduced reproduced 
fig2e-pyramidal-layer-progression partially_reproduced not_reproduced   <-- DIFF
fig2e-layer4-both-preferences reproduced reproduced 
fig2c-l23-bias-low-contrast partially_reproduced partially_reproduced 
fig2-sst-weak-selectivity partially_reproduced not_reproduced   <-- DIFF
fig2-pyramidal-selective-tile-directions partially_reproduced not_reproduced   <-- DIFF
fig2-transition-near-20-percent reproduced reproduced 
fig3-running-increases-activity reproduced reproduced 
fig3-vip-running-front-to-back reproduced reproduced 
fig3-sst-running-high-contrast partially_reproduced not_reproduced   <-- DIFF
fig3-cux2-low-over-high reproduced reproduced 
fig3-rorb-comparable-across-contrast partially_reproduced not_reproduced   <-- DIFF
[... 11 more lines not kept]
```

**Agent**

Thirteen claims differ. Several of the changes from partial to not reproduced cite "the criterion has no partial case", so I'll check whether the claims file changed between the two attempts.

**Agent calls Bash**

```bash
ls papers/ | head; ls papers/*/ 2>/dev/null | head; find . -path ./node_modules -prune -o -name "*millman*" -print 2>/dev/null | grep -v "^./earlier-entry" | head -30
```

```
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
papers/datasets/:
adams-2017.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
arbabi-2023.yaml
./transcripts/millman-2020
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
git log --format='%h %ad %s' --date=iso -- claims/millman-2020.yaml | head; git diff --stat 85f27750685 HEAD -- claims/millman-2020.yaml docs/protocol.md
```

```
6e4ab37bcb9 2026-12-08 20:22:02 +0000 Agent run on millman-2020: claims-check (success)
af99094040b 2026-12-08 20:13:34 +0000 Agent run on millman-2020: claims (success)
```

**Agent**

Claims file and protocol are the same for both attempts. Reading the criteria of the differing claims:

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/millman-2020.yaml'))
print(c.keys() if isinstance(c,dict) else type(c))
cl=c['claims'] if isinstance(c,dict) else c
ids="fig2e-pyramidal-layer-progression fig2-sst-weak-selectivity fig2-pyramidal-selective-tile-directions fig3-sst-running-high-contrast fig3-rorb-comparable-across-contrast fig4-glm-sparse-weights fig4b-vip-glm-terms fig4c-sst-glm-terms fig4d-cux2-glm-terms fig5d-vip-sst-ablation-gain fig5g-isn-transition-and-critical-weight fig5i-gain-enhancement-low-input fig5jl-pv-sst-ratio-robust".split()
for x in cl:
    if x['id'] in ids:
        print('=====',x['id']); print(yaml.dump({k:v for k,v in x.items() if k!='id'},width=150,sort_keys=False))
EOF
```

```
dict_keys(['schema_version', 'paper', 'claims', 'checks'])
===== fig2e-pyramidal-layer-progression
statement: Contrast preference of pyramidal neurons varies with layer, from a mixture of low and high contrast preferring neurons in layer 2/3 to almost
  exclusively high contrast preferring neurons in layers 5 and 6.
source: Results and discussion, paragraph 4; Figure 2e and 2f
quote: Contrast preference among pyramidal neurons systematically varied across cortical layers, exhibiting a progression from a mixture of low and high
  contrast-preferring neurons in layer 2/3 to almost exclusively high contrast-preferring neurons in layers 5 and 6
depends_on:
- fig2e-vip-low-sst-high
criterion: Model classes as in fig2e-vip-low-sst-high, under both readings. The fraction of high contrast preferring cells among responsive cells per line,
  and its hierarchical bootstrap as in code 2994d41 model_by_cre_CI_plot (10,000 resamples of mice, then sessions, then cells; the pairwise p is the smaller
  tail of the resampled difference), the "bootstrap test of difference of sample proportions" of the legend. The p-values printed on Figure 2e could not
  be read. Reproduced when, under one reading, the Cux2 fraction is the lowest of the four pyramidal lines and lies between 20% and 80%, the Rbp4 and Ntsr1
  fractions are each at least 90%, and the Cux2 fraction is below both of them at bootstrap p < 0.05. The thresholds for "mixture" and "almost exclusively"
  are fixed by the reader. The median contrast center of mass per line (Figure 2f; Methods, Contrast preference metric, at each cell's peak direction) is
  reported as well.

===== fig2-sst-weak-selectivity
statement: SST neurons have high contrast selectivity, weak direction and orientation selectivity, and varied direction preferences.
source: Results and discussion, paragraph 3; Figure 2b, 2e, 2g and 2h
[... 163 more lines not kept]
```

**Agent**

Most criteria give no explicit partial case. Checking what the protocol says about partial outcomes:

**Agent calls Bash**

```bash
grep -n -i "partial" docs/protocol.md | head -30
```

```
266:     their notes say how the partial link bears on them. A label that
521:  - `partially_reproduced`: the effect is present but weaker, or holds only in
634:If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
```

**Agent calls Bash**

```bash
sed -n 500,545p docs/protocol.md
```

```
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

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
b=yaml.safe_load(open('attempts/millman-2020-02.yaml'))
ids="fig2e-pyramidal-layer-progression fig2-sst-weak-selectivity fig2-pyramidal-selective-tile-directions fig3-sst-running-high-contrast fig3-rorb-comparable-across-contrast fig4-glm-sparse-weights fig4b-vip-glm-terms fig4c-sst-glm-terms fig4d-cux2-glm-terms fig5d-vip-sst-ablation-gain fig5g-isn-transition-and-critical-weight fig5i-gain-enhancement-low-input fig5jl-pv-sst-ratio-robust".split()
for o in b['outcomes']:
    if o['claim'] in ids:
        print('=====');print(yaml.dump(o,width=150,sort_keys=False))
EOF
```

```
=====
claim: fig2e-pyramidal-layer-progression
outcome: not_reproduced
notebook: reproduce_millman_2020.ipynb
output: claim:fig2e-pyramidal-layer-progression
notes: 'High contrast preferring fraction among responsive cells, six contrasts: Cux2 0.433 (231 cells), Rorb 0.623 (448), Rbp4 0.714 (56), Ntsr1 0.811
  (132); without 60%: 0.463, 0.616, 0.696, 0.833. Cux2 is lowest and between 0.2 and 0.8, and below Rbp4 (hierarchical bootstrap p 0.0051 to 0.0070 over
  seeds; 0.012 to 0.014 without 60%) and Ntsr1 (p < 0.0001). Rbp4 and Ntsr1 are below the 0.9 the criterion sets for almost exclusively, so the progression
  holds and its end point does not. Median contrast centre of mass Vip 8.8, Cux2 19.3, Rorb 30.3, Rbp4 41.5, Ntsr1 43.8, Sst 59.0%. The paper''s printed
  p-values could not be compared (claims file). With the code''s responsive cells (O1 variant) Cux2 0.441, Rorb 0.620, Rbp4 0.727, Ntsr1 0.806 (0.463, 0.613,
  0.709, 0.828 without 60%), Cux2 below Rbp4 at p 0.0064, so the same parts hold and fail. The criterion has no partial case, so a failed part makes the
  outcome not reproduced (changed from partially reproduced after the first verification).'
deviations:
- The threshold is the claims file's, fixed by the reader for a word the paper does not quantify; the outcome rests on it.

=====
claim: fig2-sst-weak-selectivity
outcome: not_reproduced
notebook: reproduce_millman_2020.ipynb
output: claim:fig2-sst-weak-selectivity
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i "partial" docs/*.md docs/agents/*.md | grep -v "^docs/protocol.md:5[0-9][0-9]" | cut -c1-300 | head -30
```

```
docs/badges.md:16:| All outcomes | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. |
docs/badges.md:32:- Its outcome is "reproduced". Partial reproductions do not count.
docs/badges.md:74:| All outcomes | `badge/<archive>/<id>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
docs/badges.md:149:- Outcome "reproduced". Partial reproductions do not count.
docs/badges.md:160:| All outcomes | `badge/papers/<key>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
docs/badges.md:217:- Outcome "reproduced". Partial reproductions do not count.
docs/badges.md:247:| All outcomes | `badge/authors/<ORCID iD>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
docs/design.md:61:  - `partially_reproduced`: the effect is present but weaker, or holds only
docs/design.md:70:  separately as the outcome's deviations, so that "partially reproduced" always
docs/encore.md:31:The run and its report go to `./encore-<name>-<date>/`, or `--out`. `report.md` there lists every claim with its outcome (reproduced, partially reproduced, not reproduced, or blocked) and every finding about the data, and points to the notebooks the author wrote. A failure to repro
docs/pilot-notes.md:37:  into a partial one.
docs/pilot-notes.md:126:  seven reproduced, one partially, two not reproduced and ten blocked.
docs/pilot-notes.md:130:  published summary values where there is no identifier; a partial link
docs/pipeline.md:48:`primary` (the dataset is the paper's data), `partial` (it holds part of it),
docs/pipeline.md:62:the first `partial` one. A dataset left with no usable paper is held: the chain
docs/protocol.md:266:     their notes say how the partial link bears on them. A label th
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 55,75p docs/design.md; sed -n 30,40p docs/pilot-notes.md; sed -n 11,13p docs/agents/verifier-1.md; grep -n -i "partial" docs/agents/claims*.md docs/claims*.md 2>/dev/null | head
```

```
power increases over sensorimotor cortex." An agent proposes the claims for a
  target when it starts work.
- **Attempt.** One try at reproducing the claims of a target, by one agent run
  or one person. An attempt always produces a record, whether or not it
  produces a working notebook. Each claim gets an outcome:
  - `reproduced`: the result matches the paper.
  - `partially_reproduced`: the effect is present but weaker, or holds only
    in part.
  - `not_reproduced`: the analysis ran and the result differs.
  - `blocked`: the analysis could not be done, with a reason category:
    `data_missing`, `metadata_insufficient`, `methods_underspecified`,
    `data_unreadable`, `too_large`, `other`.

  The outcome describes the result. How the test differed from the paper's
  method or data (one session of four, a substituted model) is recorded
  separately as the outcome's deviations, so that "partially reproduced" always
  means something about the effect.
- **Entry.** A directory of notebooks with metadata, as in the example-notebooks
  registry. An attempt that produces notebooks produces an entry. Entries that
  are not reproductions (data orientation, new analyses) have no claims.
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd earlier-entry; python - <<'EOF'
import json
for fn in ['ssn_millman_2020.ipynb','../entries/millman-2020/ssn_model.ipynb']:
    nb=json.load(open(fn))
    for i,c in enumerate(nb['cells']):
        tags=c.get('metadata',{}).get('tags',[])
        src=''.join(c['source'])
        if any('fig5i' in t for t in tags) or 'gain_diff' in src or ('VIP_SST_scale' in src and c['cell_type']=='code'):
            print('=====',fn,i,tags); print(src[:2500])
            for o in c.get('outputs',[]):
                t=o.get('text') or o.get('data',{}).get('text/plain','')
                print('OUT:',''.join(t)[:1500])
EOF
```

```
===== ssn_millman_2020.ipynb 18 ['claim:fig5i-gain-enhancement-low-input']
g0 = gain_of(SCALE[0.0]["r0"][:, 0])
rows = []
for s in SCALES:
    if s == 0 or s > crit_scale:
        continue
    res = SCALE[s]
    gd = gain_of(res["r0"][:, 0]) - g0  # code VIP_SST_scale: gain of (rates - rates at scale 0)
    vp = INPUTS[np.argmax(res["r0"][:, 3])]
    rows.append(dict(scale=s, peak_gain_diff=round(gd.max(), 4), at_input=INPUTS[np.argmax(gd)], vip_peak_input=vp,
                     within_10=abs(INPUTS[np.argmax(gd)] - vp) <= 10, max_abs_gain_diff_above_40=round(np.abs(gd[400:]).max(), 4)))
gi = pd.DataFrame(rows)
print(gi.to_string(index=False))
inc = bool(np.all(np.diff(gi.peak_gain_diff) > 0))
print("peak gain difference increases with every step:", inc, "; all within 10 of the VIP peak:", bool(gi.within_10.all()))
print("criterion holds:", inc and bool(gi.within_10.all()))
===== ../entries/millman-2020/ssn_model.ipynb 1 []
import os
os.environ["OMP_NUM_THREADS"] = "1"  # many small matrix products in four processes
os.environ["OPENBLAS_NUM_THREADS"] = "1"
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/millman-2020/entry.yaml; grep -n "github\|2994d41\|urlretrieve\|requests\|raw.githubusercontent\|def load_code\|def fetch" entries/millman-2020/millman.py | head -20; ls paper 2>/dev/null | head; ls papers/match | head -3
```

```
schema_version: 1
name: millman-2020
type: reproduction
title: VIP interneurons and contrast tuning in mouse V1 (Millman et al. 2020)
description: Tests the findings of Millman et al. (2020) on dandiset 000039, which holds the
  two-photon imaging (events, dF/F and running speed) of the Allen Institute's contrast tuning
  experiments in six Cre lines. It tests responsiveness, the direction bias and contrast preference
  of VIP, SST and pyramidal populations, suppression by contrast, the effect of running, and the
  Poisson GLMs of Figure 4 on the files, and runs the paper's network model for Figure 5.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_millman_2020.ipynb
  title: Reproducing Millman et al. (2020) from dandiset 000039
  runtime_minutes: 54
- path: ssn_model.ipynb
  title: The stabilized supralinear network model of Figure 5
  runtime_minutes: 10
helpers:
- millman.py
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "test_SbC\|calc_vector_sum\|resample_sessions\|chi_square\|chisq\|num_shuffles\|\.py\b" earlier-entry/millman.py | head -30; sed -n 50,80p entries/millman-2020/millman.py
```

```
236:    condition sum and E the trial count times the grand mean (code chisq_categorical.compute_chi).
247:def chisq_pvalues(mse: np.ndarray, trials: pd.DataFrame, n_shuffles: int, reading: str,
347:    code's calc_vector_sum uses arctan, which cannot tell opposite directions apart; this changes
413:    bounds, starting values and the four starting c50 values as in code contrast_model_selection.py
440:def chisq_pvalues_two_stage(mse, trials, rng, n_full: int = 200_000, n_first: int = 10_000,
447:    p = chisq_pvalues(mse, trials, n_first, "methods", rng)
450:        p[near] = chisq_pvalues(mse[:, near], trials, n_full, "methods", rng)
461:def resample_sessions(shuffle_pass: np.ndarray, specimen_ids: np.ndarray, rng) -> np.ndarray:
462:    """code resample_sessions, as written: mice drawn with replacement for each session slot, a
590:    paper's code uses (contrast_GLM.py; every column penalised, the constant too, as with a scalar
from scipy.stats import beta

DANDISET = "000039"
VERSION = "0.230223.1216"
API = "https://api.dandiarchive.org/api"
S3 = "https://dandiarchive.s3.amazonaws.com/blobs"

CODE_COMMIT = "2994d41e793a06b293a0e8fcecd6722ad2fd3585"
CODE_RAW = f"https://raw.githubusercontent.com/AllenInstitute/Contrast_Analysis/{CODE_COMMIT}"

[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && rm -rf ca && git clone -q https://github.com/AllenInstitute/Contrast_Analysis.git ca && cd ca && git checkout -q 2994d41e793a06b293a0e8fcecd6722ad2fd3585 && ls && grep -n "def test_SbC\|def calc_vector_sum\|def resample_sessions\|def compute_chi\|num_shuffles\s*=\|def chi_square\|arctan" *.py | head -30
```

```
README.md
SSN_flexible_size.py
chisq_categorical.py
contrast_GLM.py
contrast_analysis.py
contrast_decoder.py
contrast_metrics.py
contrast_model_selection.py
contrast_running.py
contrast_single_cell_trace_figures.py
contrast_utils.py
duplicate_rois.csv
targeted_manifest.csv
chisq_categorical.py:14:                          num_shuffles=1000,
chisq_categorical.py:21:    p_vals = compute_chi_shuffle(mean_sweep_events,sweep_categories,num_shuffles=num_shuffles)
chisq_categorical.py:25:def compute_chi_shuffle(mean_sweep_events,
chisq_categorical.py:27:                        num_shuffles=1000):
chisq_categorical.py:59:def compute_chi_from_blanks(mean_sweep_events,
chisq_categorical.py:61:                        num_shuffles=1000):
chisq_categorical.py:219:def compute_chi(observed,expected):
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca; sed -n 1,58p chisq_categorical.py; sed -n 215,230p chisq_categorical.py; sed -n 490,520p contrast_analysis.py; sed -n 1240,1265p contrast_analysis.py; sed -n 180,240p contrast_metrics.py
```

```
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Jun  5 15:52:22 2019

@author: dan
"""

import numpy as np

def chisq_from_stim_table(stim_table,
                          columns,
                          mean_sweep_events,
                          num_shuffles=1000,
                          verbose=False):
    #  stim_table is a pandas DataFrame with len = num_sweeps
    #  columns is a list of column names that define the categories (e.g. ['Ori','Contrast'])
    #  mean_sweep_events is a numpy array with shape (num_sweeps,num_cells)
    
    sweep_categories = stim_table_to_categories(stim_table,columns,verbose=verbose)
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca; grep -n "def compute_observed\|def compute_expected" -A 14 chisq_categorical.py | head -40; grep -n "chisq_from_stim_table\|compute_chi_shuffle" *.py | grep -v "^chisq_categorical.py:\(11\|21\|25\)" ; grep -n -i "200,000\|200000\|chi-square\|family-wise\|familywise" paper/10.7554-elife.55130.txt | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 267,269p paper/10.7554-elife.55130.txt | cut -c1-1500; grep -n "suppressed by contrast\|Suppressed by contrast\|suppressed-by-contrast" paper/10.7554-elife.55130.txt | cut -c1-600 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -o ".\{300\}( d ).\{500\}" paper/10.7554-elife.55130.txt | head -2; sed -n 270,272p paper/10.7554-elife.55130.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
b=yaml.safe_load(open('attempts/millman-2020-02.yaml'))
for o in b['outcomes']:
    if o['claim'] in ('fig2d-vip-suppressed-by-contrast','fig2a-majority-responsive','fig2c-vip-greatest-bias'):
        print(yaml.dump(o,width=150,sort_keys=False))
EOF
grep -n "arctan\|resample_sessions\|1000 shuffles\|condition sums\|sums" entries/millman-2020/millman.py | head
```

```
claim: fig2a-majority-responsive
outcome: reproduced
notebook: reproduce_millman_2020.ipynb
output: claim:fig2a-majority-responsive
notes: Methods' test (mean form, 200,000 shuffles in two stages; 53 cells needed the second stage) 0.645 of 1495 cells responsive, 0.644 to 0.646 over the
  five seeds; the code's test 0.647. Per line Vip 0.540, Sst 0.955, Cux2 0.683, Rorb 0.700, Rbp4 0.615, Ntsr1 0.444; five of six above 0.5. Without the
  Sst 250 um session 0.643 (Sst 0.981). No cell is without events, and none has events in only 1 to 3 trials, so the rule that gives a cell without events
  p = 1 changes nothing.
deviations:
- 'The Methods'' 200,000 shuffles are run in two stages: 10,000 for every cell, then 200,000 for each cell whose 10,000-shuffle p has a 99.99% binomial
  interval containing 0.01. For the four other seeds, only the cells with 0.002 < p < 0.05 under the claim''s seed are drawn again (200,000 shuffles); cells
  far from the threshold are taken as they are.'
- Trial response is the mean of the `true_false_events` series over the trial's frames, as code 2994d41 load_mean_sweep_events computes it; the series name
  does not say it holds event magnitudes.
- A cell with no event in any trial is given p = 1 (not responsive); the code's compute_chi sets its statistic to 0, so every shuffle ties and p is 0. There
  is no such cell in the 35 sessions.

claim: fig2c-vip-greatest-bias
outcome: not_reproduced
notebook: reproduce_millman_2020.ipynb
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
f=s['properties']['findings']
print(json.dumps(f,indent=1)[:5000])"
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
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca; sed -n 1265,1280p contrast_analysis.py; sed -n 346,360p contrast_metrics.py; sed -n 1,40p contrast_analysis.py | grep -n "import\|def grating_params"; grep -n "def grating_params" -A6 *.py | head; grep -n "resample_sessions(" *.py
```

```
for i_shuffle in range(num_shuffles):
            sess = int(shuffled_sessions[i_session,i_shuffle])
            shuf = np.random.choice(num_shuffles)
            shuffle_fractions[i_session,i_shuffle] = shuffle_pass[sess,shuf]
    
    return shuffle_fractions.mean(axis=0)
                
def resample_fraction(num_pass,total,num_shuffles):
    shuffle_pass = np.random.choice(total,size=(total,num_shuffles),replace=True) < num_pass
    return shuffle_pass.mean(axis=0)

def model_by_cre_barplot(df,best_model_dict,savepath):
    
    plt.figure(figsize=(6,4))
    ax = plt.subplot(111)
    
def chi_square_all_conditions(sweep_table,mean_sweep_events,session_ID,savepath):
    
    if os.path.isfile(savepath+str(session_ID)+'_chisq_all.npy'):
        p_vals = np.load(savepath+str(session_ID)+'_chisq_all.npy')
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ca; git log --oneline -3 origin/HEAD; git diff --stat 2994d41 origin/HEAD -- chisq_categorical.py contrast_analysis.py contrast_metrics.py; cd  python tools/entry.py --help 2>&1 | head -30; python - <<'EOF'
import json
nb=json.load(open('entries/millman-2020/ssn_model.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:2]: print(c['cell_type'],c.get('metadata'),''.join(c['source'])[:600])
EOF
```

```
2994d41 updated to python 3.7
c7ddda1 added license
f0ed474 initial commit
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/millman-2020 && python - <<'EOF'
import nbformat as nbf
nb = nbf.v4.new_notebook()
nb.metadata = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}}
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
cells = []
cells.append(md("""# Earlier findings checked on version 0.230223.1216

Paper: Millman et al. (2020), eLife 9:e55130, doi:10.7554/elife.55130. Dandiset 000039, version
0.230223.1216. This notebook was written by the reconcile step of attempt millman-2020-02. It checks
the findings of attempt millman-2020-01 that millman-2020-02 did not report: findings 6 and 7, both
about the paper and its published code. Each section opens with the earlier statement. The code is
the paper's repository github.com/AllenInstitute/Contrast_Analysis at commit
2994d41e793a06b293a0e8fcecd6722ad2fd3585, fetched at that commit by `millman.py`. The repository has
no later commit."""))
cells.append(code("""import ast
import json
import types
import numpy as np
import millman

CODE = {f: millman._get(f"{millman.CODE_RAW}/{f}").decode()
        for f in ["chisq_categorical.py", "contrast_analysis.py", "contrast_metrics.py", "contrast_utils.py"]}


def source_of(fname, func):
    \"\"\"The source of one function of the paper's code, as written.\"\"\"
    tree = ast.parse(CODE[fname])
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == func)
    return ast.get_source_segment(CODE[fname], node)


def load(fname, funcs, extra=None):
    \"\"\"The named functions of the paper's code, compiled unchanged in one namespace with numpy.\"\"\"
    ns = {"np": np, **(extra or {})}
    for f in funcs:
        exec(source_of(fname, f), ns)
    return types.SimpleNamespace(**{f: ns[f] for f in funcs})"""))
cells.append(code("""print("dandiset", millman.DANDISET, "version", millman.VERSION)
ver = json.loads(millman._get(f"{millman.API}/dandisets/{millman.DANDISET}/versions/{millman.VERSION}/"))
print("version", ver["version"], "|", ver["asset_count"], "assets |", ver["name"])
print("code commit", millman.CODE_COMMIT)
for f, s in CODE.items():
    print(f"  {f}: {len(s.splitlines())} lines")""", metadata={"tags": ["sanity"]}))
cells.append(md("""## Earlier finding 6

> The Figure 2d legend tests the mean over all directions at 80% against the blank at a family-wise
> error of 0.05 without naming the family, while the Methods and code (test_SbC) test the direction
> with the largest percentile at 80%. The fraction of Vip cells called suppressed is 0.11, 0.19 or
> 0.40 depending on the test. Question for the authors - which test and which family were used for
> Figure 2d?

The Figure 2d legend reads: "The mean response to all grating directions at 80% contrast must be
significantly below the mean blank response (bootstrapped distribution of mean response differences;
family-wise type 1 error < 0.05; see Materials and methods)." The Methods (Response significance by
stimulus condition and test for suppression by contrast) read: "Cells were determined to be
suppressed by high contrast if this percentile for the peak direction grating condition at 80%
contrast was below 0.05." The paper is unchanged, so the check is whether the code's test is still
the second one, with no correction. The three fractions are those of the Figure 2d claim cell of
`reproduce_millman_2020.ipynb` (claim:fig2d-vip-suppressed-by-contrast)."""))
cells.append(code("""src = source_of("contrast_metrics.py", "test_SbC")
print(src)
print("tests only the peak direction at the highest contrast:", "np.argmax(condition_responses[:,:,max_contrast_idx]" in src
      and "max_contrast_idx = 5" in src)
print("applies a family-wise correction:", any(w in src.lower() for w in ["bonferroni", "holm", "family", "alpha", "/ num"]))""",
     metadata={"tags": ["earlier-finding-6"]}))
cells.append(md("""## Earlier finding 7

> The code computes the responsiveness statistic from condition sums with 1000 shuffles where the
> Methods give condition means and 200,000 shuffles; its calc_vector_sum takes the direction with
> arctan, which cannot tell opposite directions apart; and its resample_sessions loops over sessions
> while comparing with a drawn mouse index. The first changes 1.9% of the cells' responsive status;
> the others do not change a length or a reported p here.

The Methods (Responsiveness) give O_i as the mean response over the m_i presentations of a condition,
E_i as the grand mean per presentation, and a null distribution of 200,000 statistics. The three parts
are checked on the code: the statistic's inputs and shuffle count, then `calc_vector_sum` and
`resample_sessions` run unchanged on small inputs."""))
cells.append(code("""for f in ["compute_observed", "compute_expected", "compute_chi_shuffle"]:
    print(source_of("chisq_categorical.py", f), "\\n")
print(source_of("contrast_metrics.py", "chi_square_all_conditions"))
obs, exp_ = source_of("chisq_categorical.py", "compute_observed"), source_of("chisq_categorical.py", "compute_expected")
print("observed is the condition sum:", "np.sum(observed_mat,axis=1)" in obs)
print("expected is the trial count times the grand mean:", "sweeps_per_condition.reshape(1,num_conditions) * events_per_sweep" in exp_)
print("default shuffles in chisq_from_stim_table:", ast.literal_eval(
    next(d for a, d in zip(reversed(ast.parse(source_of("chisq_categorical.py", "chisq_from_stim_table")).body[0].args.args),
                           reversed(ast.parse(source_of("chisq_categorical.py", "chisq_from_stim_table")).body[0].args.defaults))
         if a.arg == "num_shuffles")))""", metadata={"tags": ["earlier-finding-7-chisq"]}))
cells.append(code("""directions = np.arange(0, 360, 45)
va = load("contrast_analysis.py", ["calc_vector_sum"],
          extra={"grating_params": load("contrast_utils.py", ["grating_params"]).grating_params})
print(source_of("contrast_analysis.py", "calc_vector_sum"))
for peak in [0, 180, 45, 225]:
    frac = np.where(directions == peak, 1.0, 0.0)  # every cell prefers one direction
    mag, theta = va.calc_vector_sum(frac)
    print(f"all cells at {peak:3d} degrees -> magnitude {mag:.3f}, direction {np.rad2deg(theta):.1f} degrees")""",
     metadata={"tags": ["earlier-finding-7-vector-sum"]}))
cells.append(code("""rs = load("contrast_analysis.py", ["resample_sessions"])
print(source_of("contrast_analysis.py", "resample_sessions"))
# three sessions from two mice; each session's shuffle_pass is constant, equal to its index, so the
# resampled mean shows which sessions were drawn
specimen_ids = np.array([101, 101, 202])
shuffle_pass = np.repeat(np.arange(3.0)[:, None], 2000, axis=1)
np.random.seed(0)
drawn = rs.resample_sessions(shuffle_pass, specimen_ids)
print("mice:", len(np.unique(specimen_ids)), "| loop indices compared with the drawn mouse index:", list(range(len(specimen_ids))))
print("mean resampled session index:", round(drawn.mean(), 3), "| a draw by mouse, then session, gives",
      round(0.5 * 0.5 + 0.5 * 2, 3))
print("share of draws that took the session of mouse 202:", round(float(np.mean(drawn > 1 / 3)), 3))""",
     metadata={"tags": ["earlier-finding-7-resample"]}))
nb.cells = cells
nbf.write(nb, "earlier_findings.ipynb")
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat as nbf
nb = nbf.read("earlier_findings.ipynb", as_version=4)
c = nb.cells[6]
src = c.source.split("\n")
c.source = "\n".join(src[:-4] + [
 'sig = source_of("chisq_categorical.py", "chisq_from_stim_table").splitlines()[:5]',
 'print("default shuffles in chisq_from_stim_table, which chi_square_all_conditions calls without the argument:",',
 '      [l.strip() for l in sig if "num_shuffles" in l])'])
nb.cells[8].source = '''rs = load("contrast_analysis.py", ["resample_sessions"])
print(source_of("contrast_analysis.py", "resample_sessions"))
# three sessions from two mice; the session of mouse 202 passes in every shuffle and the others never,
# so the resampled mean is the share of session slots that drew mouse 202
specimen_ids = np.array([101, 101, 202])
shuffle_pass = np.array([[0.0], [0.0], [1.0]]) * np.ones((1, 2000))
np.random.seed(0)
drawn = rs.resample_sessions(shuffle_pass, specimen_ids)
print("mice:", len(np.unique(specimen_ids)), "| drawn mouse index in 0 to", len(np.unique(specimen_ids)) - 1,
      "| loop index (a session) 0 to", len(specimen_ids) - 1)
print("share of session slots that drew mouse 202:", round(float(drawn.mean()), 3),
      "| drawing mice with replacement gives 0.5")'''
nbf.write(nb, "earlier_findings.ipynb")
print(nb.cells[6].source[-400:])
EOF
```

```
xis=1)" in obs)
print("expected is the trial count times the grand mean:", "sweeps_per_condition.reshape(1,num_conditions) * events_per_sweep" in exp_)
sig = source_of("chisq_categorical.py", "chisq_from_stim_table").splitlines()[:5]
print("default shuffles in chisq_from_stim_table, which chi_square_all_conditions calls without the argument:",
      [l.strip() for l in sig if "num_shuffles" in l])
```

**Agent**

Quick run of the notebook to check it works before adding it to the entry:

**Agent calls Bash**

```bash
date -u && timeout 600 jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output $TMPDIR/ef_test.ipynb 2>&1 | tail -3; python - <<'EOF'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/ef_test.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','') or o.get('evalue','')
            t=''.join(t); print('---'); print(t[-1200:])
EOF
```

```
Exit code 1
Fri Dec 11 08:09:35 UTC 2026
Available subcommands: migrate troubleshoot trust

Jupyter command `jupyter-nbconvert` not found.
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/claude-1001/ef_test.ipynb'
```

**Agent**

`nbconvert` isn't installed outside the entry's environment, so I'll register the notebook and use the entry tooling.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/millman-2020/entry.yaml",
 "old_string": "  runtime_minutes: 10\nhelpers:",
 "new_string": "  runtime_minutes: 10\n- path: earlier_findings.ipynb\n  title: Findings of attempt millman-2020-01 checked on version 0.230223.1216\n  runtime_minutes: 1\nhelpers:"
}
```

```
The file entries/millman-2020/entry.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  && python tools/entry.py lock entries/millman-2020 2>&1 | tail -5 && python tools/entry.py check entries/millman-2020 2>&1 | tail -15
```

```
wrote millman-2020/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
git diff --stat entries/; python tools/entry.py run --help 2>&1 | grep -i -A2 "output-dir\|max-minutes\|before" | head -20
```

```
entries/millman-2020/entry.yaml | 3 +++
 1 file changed, 3 insertions(+)
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
--
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
--
  --output-dir OUTPUT_DIR
                        where executed notebooks go
  --timeout TIMEOUT     seconds allowed per cell
  --max-minutes MAX_MINUTES
                        a notebook that takes longer than this fails
  --fresh               run: execute even when the executed copies were made
--
[... 2 more lines not kept]
```

**Agent**

Before the full entry run, which takes about 65 minutes, I'll test the new notebook on its own in the entry's environment.

**Agent calls Bash**

```bash
ls -a executed/millman-2020/ 2>&1 | head; grep -n "venv\|VENV\|uv \|\.venv" tools/entry.py | head -15
```

```
ls: cannot access 'executed/millman-2020/': No such file or directory
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
```

**Agent calls Bash**

```bash
sed -n 640,700p tools/entry.py
```

```
print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
        if subprocess.run(cmd).returncode != 0:
            print(f"error: could not build the environment ({' '.join(cmd[:3])})", file=sys.stderr)
            return 1

    results, failed = [], False
    for notebook in entry["notebooks"]:
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --clear --python 3.13 tv && uv pip install -q --python tv/bin/python -r entries/millman-2020/requirements.lock.txt nbconvert ipykernel 2>&1 | tail -2; cd entries/millman-2020 && $TMPDIR/tv/bin/python -m jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output-dir $TMPDIR --output ef_test.ipynb 2>&1 | tail -3; $TMPDIR/tv/bin/python - <<'EOF'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/ef_test.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','') or o.get('evalue','')
            t=''.join(t); print('---'); print(t[-900:])
EOF
```

```
Exit code 1

[31mKeyError[39m: 'asset_count'

Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/claude-1001/ef_test.ipynb'
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/000039/versions/0.230223.1216/ | python -c "import json,sys; d=json.load(sys.stdin); print(list(d.keys())); print(d.get('assetsSummary',{}).get('numberOfFiles'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/millman-2020 && python - <<'EOF'
import nbformat as nbf
nb = nbf.read("earlier_findings.ipynb", as_version=4)
nb.cells[2].source = nb.cells[2].source.replace('''ver["asset_count"], "assets |"''', '''ver["assetsSummary"]["numberOfFiles"], "files |"''')
nbf.write(nb, "earlier_findings.ipynb")
EOF
$TMPDIR/tv/bin/python -m jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output-dir $TMPDIR --output ef_test.ipynb 2>&1 | tail -3; $TMPDIR/tv/bin/python - <<'EOF'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/ef_test.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','') or o.get('evalue','')
            t=''.join(t); print('---'); print(t[-900:])
EOF
```

```
[NbConvertApp] Converting notebook earlier_findings.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 20625 bytes to /tmp/claude-1001/ef_test.ipynb
---
dandiset 000039 version 0.230223.1216

---
version 0.230223.1216 | 100 files | Allen Institute – Contrast tuning in mouse visual cortex with calcium imaging
code commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585
  chisq_categorical.py: 233 lines
  contrast_analysis.py: 1351 lines
  contrast_metrics.py: 357 lines
  contrast_utils.py: 368 lines

---
def test_SbC(session_ID,savepath):
        
    max_contrast_idx = 5
    
    condition_responses, blank_responses = compute_blank_subtracted_NLL(session_ID,savepath)
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat as nbf
nb = nbf.read("earlier_findings.ipynb", as_version=4)
s = nb.cells[1].source
s = s.replace("import types\n", "import types\nimport warnings\n", 1)
s = s.replace("import millman\n", "import millman\n\nwarnings.filterwarnings(\"ignore\", category=SyntaxWarning)  # the paper's code has unescaped backslashes in strings\n", 1)
nb.cells[1].source = s
nbf.write(nb, "earlier_findings.ipynb")
print(s[:400])
EOF
```

```
import ast
import json
import types
import warnings
import numpy as np
import millman

warnings.filterwarnings("ignore", category=SyntaxWarning)  # the paper's code has unescaped backslashes in strings

CODE = {f: millman._get(f"{millman.CODE_RAW}/{f}").decode()
        for f in ["chisq_categorical.py", "contrast_analysis.py", "contrast_metrics.py", "contrast_utils.py"]}


def source_of(fname, fun
```

**Agent**

Notebook done. Now the record: two new `on_prompt` findings (11 and 12) and the `reconciliation` block.

**Agent calls Bash**

```bash
cd  tail -5 attempts/millman-2020-02.yaml; grep -n "^[a-z_]*:" attempts/millman-2020-02.yaml
```

```
response: 'Added the check as a notebook output (cell tagged finding-duplicate-rois): none of the 21 ROIs shares
      a cell_id with any other session of its mouse, and their positions lie no closer to the ROIs of the earlier session
      than those of the other ROIs. With that output the finding meets the condition the verifier gave, so its severity
      is raised to critical and its output now points at that cell. No verifier has yet reviewed the critical rating
      with this output.'
1:schema_version: 3
2:id: millman-2020-02
3:datasets:
9:paper: doi:10.7554/elife.55130
10:date: '2026-12-10'
11:entry: millman-2020
12:provenance:
23:inputs:
29:outcomes:
479:findings:
566:verifications:
```

**Agent calls Read**

```json
{
 "file_path": "attempts/millman-2020-02.yaml",
 "offset": 558,
 "limit": 10
}
```

```
558	  about: data
559	  statement: The trial counts differ from those the Methods give (each condition 15 to 24 times, with 30 blank trials).
560	    The 720-trial sessions hold 11 to 15 trials of each condition and 26 to 30 blank trials, and the 1176-trial sessions
561	    24 of each condition and 24 blank trials.
562	  severity: minor
563	  notebook: reproduce_millman_2020.ipynb
564	  output: sanity
565	  versions: *id001
566	verifications:
567	- date: '2026-12-11'
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/millman-2020-02.yaml",
 "old_string": "  output: sanity\n  versions: *id001\nverifications:",
 "new_string": "  output: sanity\n  versions: *id001\n- kind: methods_unavailable\n  statement: 'Question for the authors: which test, and which family for its family-wise error, gave the fractions of\n    Figure 2d? The legend tests the mean response over all directions at 80% contrast against the blank at a family-wise\n    error below 0.05 without naming the family, while the Methods and the code (test_SbC at commit 2994d41) test the\n    peak direction at 80% at 0.05 with no correction. The fraction of Vip cells called suppressed is 0.111 under the\n    legend test with Bonferroni over each line''s cells, 0.190 under the code''s test and 0.397 under the legend test\n    uncorrected.'\n  found: on_prompt\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-6\n- kind: code_mismatch\n  statement: 'The code at commit 2994d41 differs from the Methods in three places. Its responsiveness statistic uses\n    condition sums against the trial count times the grand mean, with 1000 shuffles (chisq_categorical.py, called\n    by chi_square_all_conditions), where the Methods give condition means and 200,000 shuffles. Its calc_vector_sum\n    takes the direction as -arctan(y/x), so all cells at 180 degrees give the direction 0 and all at 225 give 45. Its\n    resample_sessions compares the drawn mouse index with a loop index over sessions, so with three sessions from two\n    mice the second mouse is never drawn. The first gives 0.647 of cells responsive against 0.645 under the Methods.'\n  found: on_prompt\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-7-chisq\nverifications:"
}
```

```
The file attempts/millman-2020-02.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
grep -n "1.9\|0.019\|responsive status" earlier-entry/reproduce_millman_2020.ipynb | head -5; date -u
```

```
19:    "0.210902.2328 and 0.230223.1216; both list the same 100 assets with the same asset identifiers\n",
114:    "with urllib.request.urlopen(f\"{m.API}/dandisets/{m.DANDISET_ID}/versions/0.210902.2328/assets/?page_size=200\") as r:\n",
116:    "print(\"assets in\", m.DANDISET_VERSION, \":\", len(assets), \"; in 0.210902.2328:\", len(older))\n",
207:   "id": "4e109009",
335:   "id": "a4be3139",
Fri Dec 11 08:10:53 UTC 2026
```

**Agent**

Findings 11 and 12 are added. Now the reconciliation block:

**Agent calls Bash**

```bash
cat >> attempts/millman-2020-02.yaml <<'EOF'
reconciliation:
  earlier: millman-2020-01
  date: '2026-12-11'
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 1
    note: Finding 1 reports the same fields, start_time and stop_time of the epoch table labelled as seconds but holding
      imaging frame indices (last stop 65,354 in the earlier attempt, 65,348 in a 65,605-frame session here).
  - finding: 2
    status: still_present
    now: 4
    note: Finding 4 reports the same ROIs, unmarked in the files and listed only in the code's duplicate_rois.csv (21
      ROIs in 4 sessions, 17 of 80 Vip ROIs, so 80 Vip cells where the paper has 63). It adds that cell_id and positions
      do not reveal the pairs and rates it critical where the earlier attempt rated it major.
  - finding: 3
    status: still_present
    now: 3
    note: Finding 3 reports session 795892214 as VISp in its file and VISpm in the manifest, and finding 5 the three
      sessions of mouse 765991985, whose genotype carries both Cux2-CreERT2 and Camk2a-CreERT2 and which the manifest
      lists under both drivers. Neither repeats the earlier remark on the Camk2a-tTA donor name.
  - finding: 4
    status: still_present
    now: 10
    note: Finding 10 gives the same counts, 11 to 15 repeats and 26 to 30 blank trials in the 720-trial sessions and
      24 of each in the 1176-trial sessions, against the 15 to 24 and 30 of the Methods.
  - finding: 5
    status: still_present
    now: 6
    note: Finding 6 asks the same question, as the code computes no E-E stability and the Methods formula is garbled;
      its summed-profile reading gives the transition at inputs 3 to 5 as the earlier one did, and it adds that 30 sqrt(2/pi)
      gives 54. Finding 7 asks the related question on the bifurcation of Figure 5j.
  - finding: 6
    status: still_present
    now: 11
    note: The paper is unchanged, and test_SbC at commit 2994d41 still tests only the peak direction at 80% with no
      correction (earlier_findings.ipynb, cell tagged earlier-finding-6). This attempt's Figure 2d notes give Vip 0.111,
      0.190 and 0.397 under the three tests and take the family as an assumption, without a finding.
  - finding: 7
    status: still_present
    now: 12
    note: Run unchanged in earlier_findings.ipynb, the code at 2994d41 sums responses per condition with 1000 shuffles
      by default, its calc_vector_sum returns 0 degrees for cells all at 180 and 45 for cells all at 225, and its resample_sessions
      never draws the second mouse when three sessions come from two mice.
  outcomes:
  - claim: fig2e-pyramidal-layer-progression
    earlier: partially_reproduced
    cause: label
    note: The fractions agree (Cux2 0.444 against 0.433, Rbp4 0.696 against 0.714, Ntsr1 0.817 against 0.811); in both
      Cux2 is lowest and below the deep lines by the bootstrap, and Rbp4 and Ntsr1 stay below the 0.9 of the criterion.
      The earlier attempt called a failed part partially reproduced; this one calls it not reproduced, as the criterion
      has no partial case.
    confidence: high
  - claim: fig2-sst-weak-selectivity
    earlier: partially_reproduced
    cause: label
    note: The numbers are the same in both (Sst median gOSI 0.381 and 0.215 and DSI 0.360, below every pyramidal line;
      Sst vector sum 0.317 at 60% and 0.365 at 80%, above the null bound). The varied direction part fails in both, and
      the attempts label that differently.
    confidence: high
  - claim: fig2-pyramidal-selective-tile-directions
    earlier: partially_reproduced
    cause: label
    note: Both find the same failed part, Rbp4 median DSI 0.468 below Vip 0.494 and Rbp4 gOSI (theta) 0.303 below Vip
      0.311, with tiling holding at 3.6% or more. The earlier attempt labelled this partially reproduced and this one
      not reproduced.
    confidence: high
  - claim: fig3-sst-running-high-contrast
    earlier: partially_reproduced
    cause: label
    note: Both find running above stationary at 60 to 80% (18.2 against 4.5 x1000; 0.0181 against 0.0045) and the running
      peak at 0 degrees, with the weakest direction, 180, below half the peak (0.49 earlier, 0.468 here). The failed
      part is the same, labelled partially reproduced earlier and not reproduced here.
    confidence: high
  - claim: fig3-rorb-comparable-across-contrast
    earlier: partially_reproduced
    cause: label
    note: Under reading (b) both find the low to high ratios inside 0.67 to 1.5 (0.99 and 0.70 earlier, 0.998 and 0.706
      here) and the running enhancement ratio outside it (1.75 earlier, 1.802 here). The same part fails in both, labelled
      differently.
    confidence: high
  - claim: fig4-glm-sparse-weights
    earlier: blocked
    note: The earlier attempt left the GLM notebook out of its entry because it did not fit the time left in its run
      (too_large), so it reported no counts; this attempt ran it. None of the causes fits a run that stopped for time,
      so none is given. This attempt finds Cux2 with 5 to 10 non-zero terms under every reading, outside 10.8 to 16.5.
    supports: not_reproduced
    confidence: high
  - claim: fig4b-vip-glm-terms
    earlier: blocked
    note: Blocked earlier as it depends on fig4-glm-sparse-weights, which the earlier run left out for time; no cause
      fits, so none is given. This attempt finds 6 to 8 of the 8 named groups non-zero under every reading and never
      all of them with the largest weights.
    supports: partially_reproduced
    confidence: high
  - claim: fig4c-sst-glm-terms
    earlier: blocked
    note: Blocked earlier as it depends on fig4-glm-sparse-weights, which the earlier run left out for time; no cause
      fits, so none is given. This attempt finds the three groups non-zero with statsmodels' weights but running by contrast
      terms larger than the direction 0 term, and two groups with the converged solver.
    supports: partially_reproduced
    confidence: high
  - claim: fig4d-cux2-glm-terms
    earlier: blocked
    note: Blocked earlier as it depends on fig4-glm-sparse-weights, which the earlier run left out for time; no cause
      fits, so none is given. This attempt finds only 1 to 3 of the 8 direction terms non-zero under every reading,
      where the criterion needs six.
    supports: not_reproduced
    confidence: high
  - claim: fig5d-vip-sst-ablation-gain
    earlier: partially_reproduced
    cause: label
    note: The model runs agree (VIP peak at input 9.5; without the VIP to SST weight Pyr 2.62 to 1.59 and VIP 11.5 to
      3.4, here 2.615 to 1.594 and 11.507 to 3.351), and in both the pyramidal and PV gain peaks near 5.6 to 5.8, about
      4 a.u. below the VIP peak. The failed window part is labelled partially reproduced earlier and not reproduced here.
    confidence: high
  - claim: fig5g-isn-transition-and-critical-weight
    earlier: partially_reproduced
    cause: reading
    choice: Which normalisation of G_EE(0) the E-E stability of Figure 5g uses, given the garbled Methods formula; the
      earlier attempt scored the sum of the code's profile, 30 sqrt(2 pi), while this one ran four normalisations, found
      that only 30 sqrt(2/pi) gives the paper's transition, and adopted none.
    note: Under 30 sqrt(2 pi) both find the transition at inputs 3.0 to 5.1 and the critical weight within tolerance
      (-0.634 earlier, -0.629 to -0.635 here). The earlier attempt scored that reading as partially reproduced (assumed);
      this one found 54.0 under 30 sqrt(2/pi) and recorded the claim as blocked for methods_underspecified.
    confidence: high
  - claim: fig5i-gain-enhancement-low-input
    earlier: partially_reproduced
    cause: label
    note: Both find the gain difference peaking at inputs 0.4 to 0.9, within 10 of the VIP peak (3.9 to 9.5), and its
      peak rising and then falling to about 0.22 at scale 1.0, so the increase part fails in both. The peak values differ
      (0.73 at scale 0.5 earlier, 0.434 at 0.6 here), as the earlier cell tagged claim:fig5i-gain-enhancement-low-input
      takes a backward difference of the rate and this one np.gradient; the outcome difference is the label.
    confidence: high
  - claim: fig5jl-pv-sst-ratio-robust
    earlier: partially_reproduced
    cause: label
    note: Both find the rates diverging first at ratio 1.0, within tolerance, and the transition input not falling with
      the ratio, so each fails a part and the labels differ. They also place the bifurcation differently (0.85 earlier
      by a jump of over ten times the default network's largest step on the code's 0.05 grid, 0.97 here on a 0.01 grid),
      and the finer grid shows the rate rising continuously from 5.02 at 0.80 to 14.81 at 0.96.
    confidence: medium
EOF
python -c "import yaml; d=yaml.safe_load(open('attempts/millman-2020-02.yaml')); print(len(d['findings']), len(d['reconciliation']['outcomes']))"; python tools/entry.py check entries/millman-2020 2>&1 | tail -10
```

```
12 13
0 error(s)
```

**Agent**

The record validates (12 findings, 13 outcome items) and the entry check gives 0 errors. Checking the new text for banned words, then the full entry run (about 65 minutes):

**Agent calls Bash**

```bash
sed -n '/^reconciliation:/,$p' attempts/millman-2020-02.yaml | grep -n -i "—\|rather\|genuinely\|actually" ; grep -c "—\|rather" entries/millman-2020/earlier_findings.ipynb; date -u
```

```
0
Fri Dec 11 08:12:13 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py run entries/millman-2020 2>&1 | tail -20; date -u
```

```
Installed kernelspec registry-millman-2020 in executed/millman-2020/.venv/share/jupyter/kernels/registry-millman-2020
pass  reproduce_millman_2020.ipynb  (3394 s)
pass  ssn_model.ipynb  (1088 s)
pass  earlier_findings.ipynb  (4 s)
Fri Dec 11 09:27:04 UTC 2026
```

**Agent**

All three notebooks pass (`earlier_findings.ipynb` in 4 s). Last checks: the executed outputs, the final entry check, and whether `earlier-entry/` is ignored by git, since I filled it in myself.

**Agent calls Bash**

```bash
grep -n "earlier-entry\|executed" .gitignore; git check-ignore -v earlier-entry/millman.py; python - <<'EOF'
import json
nb=json.load(open('executed/millman-2020/earlier_findings.ipynb'))
for c in nb['cells']:
    for o in c.get('outputs',[]):
        t=''.join(o.get('text','')); 
        for l in t.splitlines():
            if any(k in l for k in ['True','False','degrees ->','share','default shuffles','version 0.']): print(l)
EOF
python tools/entry.py check entries/millman-2020 2>&1 | tail -3; git status --short
```

```
6:executed/
dandiset 000039 version 0.230223.1216
version 0.230223.1216 | 100 files | Allen Institute – Contrast tuning in mouse visual cortex with calcium imaging
tests only the peak direction at the highest contrast: True
applies a family-wise correction: False
observed is the condition sum: True
expected is the trial count times the grand mean: True
default shuffles in chisq_from_stim_table, which chi_square_all_conditions calls without the argument: ['num_shuffles=1000,']
all cells at   0 degrees -> magnitude 1.000, direction -0.0 degrees
all cells at 180 degrees -> magnitude 1.000, direction -0.0 degrees
all cells at  45 degrees -> magnitude 1.000, direction 45.0 degrees
all cells at 225 degrees -> magnitude 1.000, direction 45.0 degrees
share of session slots that drew mouse 202: 0.0 | drawing mice with replacement gives 0.5
0 error(s)
 M attempts/millman-2020-02.yaml
 M entries/millman-2020/entry.yaml
 M tools/build_site.py
 M tools/runner/chain.sh
 M tools/site_assets/app.css
?? .bash_profile
[... 13 more lines not kept]
```

**Agent**

`earlier-entry/` is not in `.gitignore`. It was empty when the run started, and I filled it from git history, so I'll empty it again. That way the workflow can't commit the copies.

**Agent calls Bash**

```bash
rm earlier-entry/README.md earlier-entry/entry.yaml earlier-entry/millman.py earlier-entry/reproduce_millman_2020.ipynb earlier-entry/requirements.in earlier-entry/requirements.lock.txt earlier-entry/ssn_millman_2020.ipynb && ls -A earlier-entry; git diff --stat; date -u
```

```
.claude
 attempts/millman-2020-02.yaml   | 163 +++++++++++++
 entries/millman-2020/entry.yaml |   3 +
 tools/build_site.py             | 504 +++++++++++++++++++++++++++++++++++++++-
 tools/runner/chain.sh           |   9 +-
 tools/site_assets/app.css       |  38 +++
 5 files changed, 709 insertions(+), 8 deletions(-)
Fri Dec 11 09:27:27 UTC 2026
```

**Agent**

The reconciliation is written into `attempts/millman-2020-02.yaml`. The new notebook `entries/millman-2020/earlier_findings.ipynb` is listed in `entry.yaml`. The entry is locked, `entry.py check` gives 0 errors, and all three notebooks pass a clean `entry.py run`. Nothing is committed.

**1. Blind: yes (`blind: true`).** The audit flagged six lines. They are links to docs, the registry README, the clone of the paper's code, and the attempt's own runner URL. When the author listed `attempts/` in its runs, it saw only `millman-2020-02`.

**2. Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Epoch start/stop times are frame indices labelled as seconds | still_present | 1 |
| 2 | Re-imaged ROIs are not marked in the files | still_present | 4 |
| 3 | Genotype of mouse 765991985 and area of session 795892214 | still_present | 3 (genotype part also in 5) |
| 4 | Trial counts differ from the Methods | still_present | 10 |
| 5 | E-E stability of Figure 5g cannot be computed from the paper | still_present | 6 |
| 6 | Figure 2d: which test and which family-wise family | still_present, checked in notebook | 11 (new, `found: on_prompt`) |
| 7 | Code differs from the Methods in three places | still_present, checked in notebook | 12 (new, `found: on_prompt`) |

For finding 7, the notebook runs the paper's code unchanged. The responsiveness test uses condition sums and 1000 shuffles. `calc_vector_sum` returns 0 degrees for cells that all prefer 180. `resample_sessions` never draws the second mouse when three sessions come from two mice.

**3. New findings:** 2, 5, 7, 8 and 9.

**4. Outcomes that changed (13 claims)**
- **`label` (8 claims):** fig2e-pyramidal-layer-progression, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions, fig3-sst-running-high-contrast, fig3-rorb-comparable-across-contrast, fig5d, fig5i and fig5jl.
  - Both attempts get essentially the same numbers and fail the same part of the criterion. The earlier one recorded that as partially reproduced. This one recorded not reproduced, because the criterion has no partial clause.
  - In fig5i the peak values differ (0.73 against 0.434) because the two attempts compute the gain differently. The outcome difference is still the label.
  - In fig5jl the bifurcation also differs (0.85 against 0.97). This attempt's finer grid shows the rate rising smoothly through 0.85. The label still decides the outcome.
- **fig5g, `reading`:** under the normalisation both attempts share, they get the same results. The earlier attempt scored that one reading. This attempt ran four normalisations, found that only 30 sqrt(2/pi) matches the paper, and blocked the claim instead of picking one.
- **fig4 GLM, 4 claims:** earlier blocked as `too_large`; this attempt ran them. The earlier run left the GLM notebook out because it ran out of time. I left `cause` out because no option fits. `supports` follows this attempt's results: not reproduced for fig4 and fig4d, partially reproduced for fig4b and fig4c.

**5. Things in the protocol that did not fit**
- **No cause for a time-blocked claim:** none of the causes covers an earlier attempt blocked because its run ran out of time.
- **Partial outcomes are undefined:** the protocol doesn't say whether a criterion with no partial clause allows `partially_reproduced`. That gap alone explains 8 of the 13 differences, so I gave no `supports` on those.
- **Earlier entry not provided:** `earlier-entry/` was empty, and the checkout was a single shallow commit. `git log -1 -- attempts/millman-2020-01.yaml` returned this attempt's own commit, so `git show` would have given the new entry. I fetched more history and used commit 85f2775 (2026-12-09), whose message says "author (failure)". I then emptied `earlier-entry/` again, because it is not in `.gitignore` and the workflow might have committed it.
- **Runtime mismatch:** `ssn_model.ipynb` took 18 minutes against the 10 listed in `entry.yaml`. I left it alone because it belongs to the blind attempt.

## End of run

54 turns, 87 minutes, $3.27 at API prices, result: success.
