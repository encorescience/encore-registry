# scala-2021 · reconcile · run 48931669080

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs attempts entries tools schemas; grep -n "^#" docs/protocol.md
```

```
Sat Dec 12 04:41:16 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
earlier-entry
entries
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
[... 998 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/reconcile.md 2>/dev/null | head -200; ls docs/agents
```

```
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`, when the check shows the problem is gone;
   - `still_present`, when it is still there: add it to `{attempt}`'s findings with `found: on_prompt` and a statement in the protocol's usual style, and point `now` at it;
   - `not_checked`
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/scala-2021-03.yaml; echo ======; cat attempts/scala-2021-02.yaml
```

```
<persisted-output>
Output too large (127.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48ccbf63-5a78-47da-a4e7-dbed8d12c4ac/tool-results/bcmp17pht.txt

Preview (first 2KB):
schema_version: 3
id: scala-2021-03
datasets:
- archive: dandi
  id: "000008"
  version: 0.211014.0809
  doi: 10.48324/dandi.000008/0.211014.0809
  relation: primary
- archive: dandi
  id: "000035"
  version: 0.211014.0808
  doi: 10.48324/dandi.000035/0.211014.0808
  relation: primary
paper: doi:10.1038/s41586-020-2907-3
date: 2026-12-11
entry: scala-2021
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
for a in ['scala-2021-02','scala-2021-03']:
    d=yaml.safe_load(open(f'attempts/{a}.yaml'))
    print('=====',a, list(d.keys()))
    print(d.get('datasets'), d.get('entry'), d.get('provenance',{}).get('agent'))
    print('n outcomes', len(d['outcomes']), 'n findings', len(d.get('findings',[])))
EOF
```

```
===== scala-2021-02 ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications', 'findings_review']
[{'archive': 'dandi', 'id': '000008', 'version': '0.211014.0809', 'doi': '10.48324/dandi.000008/0.211014.0809', 'relation': 'primary'}] scala-2021-000008 {'harness': 'Claude Code (GitHub Actions)', 'model': 'claude-opus-5-5', 'protocol': 'pilot-10'}
n outcomes 35 n findings 11
===== scala-2021-03 ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']
[{'archive': 'dandi', 'id': '000008', 'version': '0.211014.0809', 'doi': '10.48324/dandi.000008/0.211014.0809', 'relation': 'primary'}, {'archive': 'dandi', 'id': '000035', 'version': '0.211014.0808', 'doi': '10.48324/dandi.000035/0.211014.0808', 'relation': 'primary'}] scala-2021 {'harness': 'Claude Code', 'model': 'claude-opus-5-5', 'protocol': 'pilot-20'}
n outcomes 48 n findings 14
```

**Agent calls Bash**

```bash
tools/blind.sh audit scala-2021 2>&1 | head -100
```

```
<persisted-output>
Output too large (32.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48ccbf63-5a78-47da-a4e7-dbed8d12c4ac/tool-results/bb6vhpbof.txt

Preview (first 2KB):
transcripts/scala-2021/author-revise-1.md:82:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/scala-2021/author-revise-2.md:76:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/scala-2021/author.md:52:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/scala-2021/author.md:3649: "content": "schema_version: 3\nid: scala-2021-03\ndatasets:\n- archive: dandi\n  id: \"000008\"\n  version: 0.211014.0809\n  doi: 10.48324/dandi.000008/0.211014.0809\n  relation: primary\n- archive: dandi\n  id: \"000035\"\n  version: 0.211014.0808\n  doi: 10.48324/dandi.000035/0.211014.0808\n  relation: primary\npaper: doi:10.1038/s41586-020-2907-3\ndate: 2026-12-11\nentry: scala-2021\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48876061638\ninputs:\n- what: The paper's code and preprocessed tables, read at run time. Code (ephys_extractor.py, ephys_features.py,\n    the functions extract_spike_features and get_cell_features of preprocess-ephys-files.ipynb cells 16 and 20,\n    rnaseqTools.py, sparseRRR.py); the per-cell metadata tables (m1_patchseq_meta_data.csv,\n    m1_patchseq_phys_temp_meta_data.csv), used for the soma depth in µm, the five exclusions, hold time and yield\n    after the link claims; the published feature tables (m1_patchseq_ephys_fe
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48ccbf63-5a78-47da-a4e7-dbed8d12c4ac/tool-results/bb6vhpbof.txt; wc -l $f; cut -c1-300 $f; cat tools/blind.sh | sed -n '1,200p' | grep -n "audit"
```

```
4 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48ccbf63-5a78-47da-a4e7-dbed8d12c4ac/tool-results/bb6vhpbof.txt
transcripts/scala-2021/author-revise-1.md:82:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/scala-2021/author-revise-2.md:76:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/scala-2021/author.md:52:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/scala-2021/author.md:3649: "content": "schema_version: 3\nid: scala-2021-03\ndatasets:\n- archive: dandi\n  id: \"000008\"\n  version: 0.211014.0809\n  doi: 10.48324/dandi.000008/0.211014.0809\n  relation: primary\n- archive: dandi\n  id: \"000035\"\n  version: 0.211014.0808\n  doi: 10.4
6:#   tools/blind.sh audit   PAPER               print the lines of this attempt's author transcripts that point at
18:# an agent that goes looking on the web; `audit` is how the reconcile step checks that it did not.
25:if [ "$cmd" = audit ]; then
88:echo "usage: tools/blind.sh hide|restore PAPER ROLE STASH, or tools/blind.sh audit PAPER" >&2; exit 2
```

**Agent calls Bash**

```bash
sed -n 20,60p tools/blind.sh; ls transcripts/scala-2021/
```

```
cmd=$1; d=$2
# The paper's attempt records, oldest first: attempts/<key>-NN.yaml, and not another paper's whose key
# begins with this one (daume-2024-phase-01 is not daume-2024's).
records_of(){ ls attempts/ 2>/dev/null | grep -E "^${d}-[0-9]{2}\.yaml$" | sed 's#^#attempts/#' | sort || true; }

if [ "$cmd" = audit ]; then
  # The earlier attempts' ids: every record but the newest, which is this attempt's.
  earlier=$(records_of | sed '$d' | xargs -n 1 basename 2>/dev/null | sed 's/\.yaml$//' | paste -sd '|' -)
  grep -nE "encorescience\.org|encorescience\.github\.io|encorescience/encore|catalystneuro\.github\.io|reproduction-registry|catalystneuro/encore|attempt-[0-9]{2}/|git (log|show)${earlier:+|$earlier}" \
    transcripts/"$d"/author*.md 2>/dev/null || true
  exit 0
fi

role=$3; stash=$4
records=$(records_of)
# The author's run starts a new attempt, so every record is an earlier one; for the runs after it, the newest
# record is this attempt's own.
[ "$role" = author ] || records=$(echo "$records" | sed '$d')

if [ "$cmd" = hide ]; then
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/scala-2021; grep -o "encorescience/encore[^ \"]*" author.md | sort | uniq -c; grep -nE "scala-2021-0[12]|scala-2021-000008|scala-2021-000035|earlier-entry|attempts/scala|transcripts/scala-2021/0000" author*.md | cut -c1-250 | head -30
```

```
1 encorescience/encore-registry/actions/runs/48876061638\ninputs:\n-
      1 encorescience/encore-registry/blob/main/docs/pilot-notes.md));
author-report.md:1:I finished the attempt on both datasets. The entry is in `entries/scala-2021`, the record is `attempts/scala-2021-03.yaml`, and the verifier's package was built with `handover`. Both notebooks ran clean with `entry.py all`, and the
author-revise-1.md:100:cat transcripts/scala-2021/author-report.md; wc -l attempts/scala-2021-03.yaml entries/scala-2021/*; cat entries/scala-2021/entry.yaml; ls executed/scala-2021 2>/dev/null; ls questions/scala-2021* 2>/dev/null; ls claims | grep 
author-revise-1.md:104:I finished the attempt on both datasets. The entry is in `entries/scala-2021`, the record is `attempts/scala-2021-03.yaml`, and the verifier's package was built with `handover`. Both notebooks ran clean with `entry.py all`, and
author-revise-1.md:131: "file_path": "attempts/scala-2021-03.yaml"
author-revise-1.md:2194: "file_path": "attempts/scala-2021-03.yaml",
author-revise-1.md:2201:The file attempts/scala-2021-03.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
author-revise-1.md:2209: "file_path": "attempts/scala-2021-03.yaml",
author-revise-1.md:2216:The file attempts/scala-2021-03.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
author-revise-1.md:2224: "file_path": "attempts/scala-2021-03.yaml",
author-revise-1.md:2231:The file attempts/scala-2021-03.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
author-revise-1.md:2239: "file_path": "attempts/scala-2021-03.yaml",
author-revise-1.md:2246:The file attempts/scala-2021-03.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
author-revise-1.md:2254: "file_path": "attempts/scala-2021-03.yaml",
author-revise-1.md:2261:The file attempts/scala-2021-03.yaml ha
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -nE "scala-2021-0[12]|scala-2021-0000|earlier attempt|previous attempt|first attempt" transcripts/scala-2021/author*.md | cut -c1-250 | head
```

```
transcripts/scala-2021/author-report.md:1:I finished the attempt on both datasets. The entry is in `entries/scala-2021`, the record is `attempts/scala-2021-03.yaml`, and the verifier's package was built with `handover`. Both notebooks ran clean with 
transcripts/scala-2021/author-revise-1.md:104:I finished the attempt on both datasets. The entry is in `entries/scala-2021`, the record is `attempts/scala-2021-03.yaml`, and the verifier's package was built with `handover`. Both notebooks ran clean w
transcripts/scala-2021/author-revise-1.md:2171:        # A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
transcripts/scala-2021/author-revise-2.md:1345:278:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
transcripts/scala-2021/author.md:4048:I finished the attempt on both datasets. The entry is in `entries/scala-2021`, the record is `attempts/scala-2021-03.yaml`, and the verifier's package was built with `handover`. Both notebooks ran clean with `ent
```

**Agent**

The audit's four hits are the protocol's pilot-notes link and the author's own run URL in its record. Nothing points at an earlier attempt's results, so the author was blind. Next, the findings.

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
for a in ['scala-2021-02','scala-2021-03']:
    d=yaml.safe_load(open(f'attempts/{a}.yaml'))
    print('=====',a)
    for i,f in enumerate(d['findings'],1):
        print(f'--- #{i}', {k:v for k,v in f.items() if k!='statement'})
        print(f['statement'])
    if 'findings_review' in d: print('REVIEW', d['findings_review'])
EOF
```

```
===== scala-2021-02
--- #1 {'kind': 'other', 'about': 'data'}
Three pairs of files hold identical voltage recordings although each pair is two different cells of one mouse, with different depths and read counts, two of the pairs from different slices, and in one pair different t-types (20190731_sample_5 and 20190731_sample_8; 20181116_sample_2 and 20181116_sample_4; 20190829_sample_2 and 20190829_sample_6). The paper's feature table has identical values for each pair, so the duplication predates the deposit and the paper analysed each recording twice. Which cell each recording belongs to is not recorded.
--- #2 {'kind': 'other', 'about': 'data'}
Three files (20190128_sample_3, 20180215_sample_1, 20190222_sample_5) hold other traces than the ones the paper's published features were computed from; one of them has 41 sweeps. The features of 1,320 files reproduce the published table on every feature but the rheobase, which the paper fits with an unseeded random procedure.
--- #3 {'kind': 'metadata_error'}
The field cortical_thickness_4x holds the soma depth and cortical_thickness_um the cortical thickness, both in 4x image units (the paper's table columns Soma depth (4x) and Cortical thickness (4x)). The field soma_depth_um is present in 43 files and empty in all. The paper's µm soma depths and cortical thicknesses, which its analyses use, are not in the dandiset.
--- #4 {'kind': 'metadata_error'}
Voltage series are labelled volts with conversion 1 but hold millivolts; stimulus series are labelled amperes but hold picoamperes.
--- #5 {'kind': 'data_missing'}
No series has a start time (starting_time is NaN in all 104,409 voltage series) and there are no timestamps, so the timing of sweeps, including the 1.3 or 1.4 s intervals the Methods give, is lost. Each file holds a single series of current steps, while the Methods say the series was repeated for most neurons.
--- #6 {'kind': 'metadata_insufficient'}
The five cells with a t-type that the paper excludes (four with ex
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/scala-2021 earlier-entry; cat entries/scala-2021/entry.yaml; grep -n -i -E "duplicat|identical|20190731_sample_5|20190128_sample_3|20190625_sample_13|1,025|1025" attempts/scala-2021-03.yaml | cut -c1-300
```

```
earlier-entry:

entries/scala-2021:
README.md
entry.yaml
requirements.in
requirements.lock.txt
scala.py
scala_000008.ipynb
scala_000035.ipynb
schema_version: 1
name: scala-2021
type: reproduction
title: Phenotypic variation of transcriptomic cell types in mouse motor cortex (Scala, Kobak et al. 2021)
description: Tests the findings of Scala, Kobak et al. (2021) on dandisets 000008 (1,328 Patch-seq neurons
  of mouse motor cortex at room temperature) and 000035 (185 neurons at 34 degrees). The electrophysiological
  features are extracted from the NWB files with the paper's own code and compared with the paper's tables;
  the family and t-type analyses, the cohort counts, the layer findings and the 34 degree comparisons are
  repeated on them, with the paper's published count tables, morphometrics and reduced 10x reference where a
  claim needs them.
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
c=$(git log -1 --format=%H -- attempts/scala-2021-02.yaml); echo $c; git show --stat $c | head; git ls-tree --name-only $c entries/scala-2021-000008/; for f in $(git ls-tree --name-only $c entries/scala-2021-000008/); do git show $c:$f > earlier-entry/$(basename $f); done; ls -la earlier-entry; git status --short | head
```

```
f3d11c2cbc3ac980e0232c1fa7a6e10130d66624
commit f3d11c2cbc3ac980e0232c1fa7a6e10130d66624
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Sat Dec 12 04:36:03 2026 +0000

    Agent run on scala-2021: author-revise-2 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/48923853588
    
    Account: unverified

entries/scala-2021-000008/README.md
entries/scala-2021-000008/entry.yaml
entries/scala-2021-000008/requirements.in
entries/scala-2021-000008/requirements.lock.txt
entries/scala-2021-000008/scala.py
entries/scala-2021-000008/scala_2021_ephys.ipynb
entries/scala-2021-000008/scala_2021_sequencing.ipynb
entries/scala-2021-000008/scala_2021_transcriptomics.ipynb
total 208
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed 2>/dev/null; python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/scala-2021-02.yaml'))
b=yaml.safe_load(open('attempts/scala-2021-03.yaml'))
oa={o['claim']:o for o in a['outcomes']}
ob={o['claim']:o for o in b['outcomes']}
for c in list(oa)+[c for c in ob if c not in oa]:
    x=oa.get(c,{}).get('outcome'); y=ob.get(c,{}).get('outcome')
    flag='DIFF' if (x and y and x!=y) else ''
    print(f"{c:40s} {str(x):22s} {str(y):22s} {flag}")
print(list(ob[next(iter(ob))].keys()))
EOF
```

```
link-metadata-table                      reproduced             reproduced             
link-ephys-features                      reproduced             reproduced             
cohort-cells-mice                        reproduced             reproduced             
cohort-ages                              reproduced             reproduced             
cohort-genotypes                         partially_reproduced   partially_reproduced   
stimulus-protocol                        partially_reproduced   blocked                DIFF
soma-depth-count                         reproduced             reproduced             
ed4-example-cell                         reproduced             reproduced             
ephys-feature-count                      reproduced             reproduced             
fig2-family-features                     reproduced             reproduced             
fig3d-families-ephys                     reproduced             reproduced             
ed6-it-et-room-features                  reproduced             reproduced             
ed6-physiological-temperature            blocked                None                   
fig1a-ttype-coverage                     partially_reproduced   partially_reproduced   
fig1b-depth-layers                       partially_reproduced   partially_reproduced   
l45-it1-boundary                         reproduced             reproduced             
fig4c-distance-correlation               reproduced             not_reproduced         DIFF
ed7-within-families                      reproduced             reproduced             
fig4d-it-depth                           reproduced             reproduced             
fig4a-vip-tau                            blocked                blocked                
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
git log --oneline | wc -l; git log --oneline -5 -- claims/scala-2021.yaml; python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/scala-2021-02.yaml'))
b=yaml.safe_load(open('attempts/scala-2021-03.yaml'))
oa={o['claim']:o for o in a['outcomes']}
ob={o['claim']:o for o in b['outcomes']}
for c in ['stimulus-protocol','fig4c-distance-correlation','fig5d-sst-pvalb-calb2-firing']:
    print('#######',c)
    print('--02--'); print(yaml.dump(oa[c],allow_unicode=True,width=150))
    print('--03--'); print(yaml.dump(ob[c],allow_unicode=True,width=150))
EOF
```

```
1
f3d11c2 Agent run on scala-2021: author-revise-2 (success)
####### stimulus-protocol
--02--
claim: stimulus-protocol
deviations:
- The interval part of the criterion could not be applied; conformance is judged on the steps alone.
notebook: scala_2021_ephys.ipynb
notes: Every step lasts 600 ms (samples 2,500 to 17,500 at 25 kHz) and every series rises in 20 pA steps. 1,183 cells (89.1%) start at -200 pA, 90 at -100
  pA and the rest between -320 and -80 pA; 112 cells go above 1,380 pA (87 to 1,480, one to 1,780). 89.0% conform on the steps, between the criterion's
  80% and 95%. The departures are mostly one shift of the whole series, as 87 of the 90 cells that start at -100 pA end at 1,480 pA. The intervals between
  pulses cannot be tested, as no series has a start time, and no file holds a second series (0 cells), so the repeated stimulation is not in the dandiset.
outcome: partially_reproduced
output: claim:stimulus-protocol

--03--
blocked_by: data_missing
claim: stimulus-protocol
notebook: scala_000008.ipynb
notes: The interval between pulses and the repeated series cannot be tested; every sweep has a NaN starting time and no file holds a second series (finding
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/scala-2021.yaml'))
cl=d['claims'] if isinstance(d,dict) and 'claims' in d else d
for c in cl:
    if c['id'] in ('stimulus-protocol','fig4c-distance-correlation','fig5d-sst-pvalb-calb2-firing'):
        print(yaml.dump(c,allow_unicode=True,width=150))
EOF
```

```
criterion: For every cell, the stimulus of each sweep is read from the file. A cell conforms when every step lasts 600 ms (to within 1 ms), the first step
  of each series is -200 pA, consecutive steps differ by 20 pA, and the largest is at most 1,380 pA. The interval between pulses is taken as onset to onset,
  the reading the code's 0.1 s to 0.7 s stimulus window within each sweep allows, or as offset to onset; both are reported, and an interval conforms when
  it is 1.3 or 1.4 s (to within 0.05 s) under either. "Most" neurons repeated is read as more than half of cells with a second series starting again at
  -200 pA. The paper gives no margins; the 1 ms and 0.05 s timing margins and the 95% and 80% shares of cells are standard choices for "each neuron" under
  recording jitter, not the paper's, and are named as such. Reproduced when at least 95% of cells conform on steps and intervals and more than half have
  repeats; partially reproduced when at least 80% conform; not reproduced otherwise.
datasets:
- 000008
id: stimulus-protocol
quote: Each neuron was injected with 600-ms-long current pulses starting from −200 pA and up to 1,380 pA with 20-pA increment steps (in some cases stimulation
  was stopped before reaching 1,380 pA). There were 1.3- or 1.4-s intervals between successive current pulses, depending on the used setup. For most neurons,
  the stimulation was then repeated multiple times from the beginning.
source: Methods, Patch-seq recording procedures, paragraph 4
statement: Each neuron was stimulated with 600 ms current pulses from -200 pA upwards in 20 pA steps up to 1,380 pA (sometimes stopped earlier), with 1.3
  or 1.4 s between pulses, and for most neurons the series was repeated several times.

criterion: As the Methods (Within-family analysis) and the code (families.ipynb, cell for the main figure) do it. Cells with a t-type, not excluded, with
  all 17 features; the 17 features (four log-transformed) standardized over all cells with all features
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/scala-2021-02.yaml'))
print(yaml.dump(a['inputs'],allow_unicode=True,width=150))
b=yaml.safe_load(open('attempts/scala-2021-03.yaml'))
print(yaml.dump(b['inputs'],allow_unicode=True,width=150))
EOF
grep -n -i "10x\|pickle\|zenodo\|reference" earlier-entry/scala.py | head -40
```

```
- source: https://github.com/berenslab/mini-atlas at commit 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9
  what: The paper's code and preprocessed data, read at a pinned commit. Code executed unchanged, the feature extraction (code/ephys_extractor.py, code/ephys_features.py,
    and the functions extract_spike_features and get_cell_features of code/preprocess-ephys-files.ipynb), the mapping functions (code/rnaseqTools.py) and
    the sparse reduced-rank regression (code/sparseRRR.py). Data, the per-cell metadata table (data/m1_patchseq_meta_data.csv; exclusions, µm soma depths,
    hold time, cDNA yield), the published feature table (data/m1_patchseq_ephys_features.csv), the exon and intron count tables and gene lengths, the ion
    channel gene list, the morphometric features and z-profiles, the reference cluster annotation (data/raw/allen/yao2020/cluster.annotation.csv) and the
    reference t-SNE coordinates (data/processed/rnaseq/10x-tsne-*.pickle).
- source: Zenodo record 5118962, doi:10.5281/zenodo.5118962
  what: The paper's preprocessed Allen Institute reference data (reduced-allen-data.zip, the seven MOp reference data sets of Yao et al. 2021 and the Tasic
    et al. 2018 data set, as the code reads them), read member by member over HTTP range requests.

- source: https://github.com/berenslab/mini-atlas at commit 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9
  what: The paper's code and preprocessed tables, read at run time. Code (ephys_extractor.py, ephys_features.py, the functions extract_spike_features and
    get_cell_features of preprocess-ephys-files.ipynb cells 16 and 20, rnaseqTools.py, sparseRRR.py); the per-cell metadata tables (m1_patchseq_meta_data.csv,
    m1_patchseq_phys_temp_meta_data.csv), used for the soma depth in µm, the five exclusions, hold time and yield after the link claims; the published feature
    tables (m1_patchseq_ephys_features.csv, m1_patchseq_phys_temp_ephys_features.csv), used only as reference in the link claims and in variants; t
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 470,620p earlier-entry/scala.py
```

```
# --------------------------------------------------------------------------------------------
# Outside inputs for the transcriptomic claims (claims file: with_inputs and elsewhere claims)
# --------------------------------------------------------------------------------------------

# The paper's preprocessed Allen Institute reference data (Zenodo record 5118962; the code's
# reduced-allen-data folder). Read member by member over HTTP range requests.
ZENODO_ZIP = "https://zenodo.org/api/records/5118962/files/reduced-allen-data.zip/content"
_MODULES = {}


def paper_module(name: str) -> types.ModuleType:
    """A module of the paper's code (mini-atlas/code/<name>.py at the pinned commit), executed unchanged."""
    import sys
    if name in _MODULES:
        return _MODULES[name]
    import matplotlib
    matplotlib.use("Agg")
    if name == "sparseRRR":
        _install_glmnet_substitute()
    src = _get(f"{MINI_ATLAS}/code/{name}.py").text
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "def reference\|clusterNames\|annotation\|zenodo\|def family" entries/scala-2021/scala.py | head -30
```

```
311:def reference_10x():
313:    (10X_cells_v2_AIBS.pickle), streamed from the zip of Zenodo record 5118962."""
315:    z = zipfile.ZipFile(remfile.File("https://zenodo.org/records/5118962/files/reduced-allen-data.zip"))
```

**Agent calls Bash**

```bash
sed -n 290,420p entries/scala-2021/scala.py
```

```
mod = types.ModuleType(name)
    mod.glmnet = _glmnet_shim
    import matplotlib
    matplotlib.use("Agg")
    exec(compile(src, name + ".py", "exec"), mod.__dict__)
    return mod


# ----------------------------------------------------------------------------- the paper's tables
def mini_atlas_csv(name, **kw):
    return pd.read_csv(RAW + "data/" + name, **kw)


def code_outputs(notebook, cell):
    """The text outputs stored in cell `cell` (from 0) of the code's notebook code/<notebook> at
    MINI_ATLAS, as the paper's authors ran it; for reference only, never a measured value."""
    c = requests.get(RAW + "code/" + notebook, timeout=120).json()["cells"][cell]
    return " | ".join("".join(o.get("text", [])).strip().replace("\n", " | ")
                      for o in c.get("outputs", []) if o.get("text"))

[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('entries/scala-2021/scala_000008.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    src=''.join(c['source'])
    if any('fig4c' in t for t in tags) or 'reference_10x' in src or 'clusterNames' in src:
        print('### cell',i,tags); print(src[:4000])
EOF
```

```
### cell 90 []
ref = scala.reference_10x()
names10 = list(ref["neurons"]["clusterNames"])
print({k: (ref[k]["counts"].shape, len(np.unique(ref[k]["clusters"]))) for k in ["neurons", "pvsst", "viplamp", "exc"]})
to_ref = lambda tt: tt
fam_codevec = [n_.split()[0] if n_.split()[0][1] not in "2456" else n_.split()[1][:2] for n_ in names10]
fam_codevec[-5:] = ["CT"] * 5
FAM_CODE = dict(zip(names10, fam_codevec))
print("the code's family of the L6b and NP types:", {k: v for k, v in FAM_CODE.items() if k.startswith(("L6b", "L5/6"))})
print("dandiset t-types not among the reference names:", sorted({t_ for t_ in ttype[has_type].unique() if to_ref(t_) not in names10}))


def mean_rna(group, min_cells=10):
    out = {}
    cl = ref[group]["clusters"]
    for c, nm in enumerate(names10):
        ind = cl == c
        if ind.sum() >= min_cells:
            out[nm] = np.asarray(np.log1p(ref[group]["counts"][ind, :]).mean(axis=0)).ravel()
    return out
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 600 python - <<'EOF'
import remfile, zipfile, requests, pandas as pd, io
z = zipfile.ZipFile(remfile.File("https://zenodo.org/records/5118962/files/reduced-allen-data.zip"))
for zi in z.infolist(): print(zi.filename, zi.file_size, zi.compress_size)
MA="https://raw.githubusercontent.com/berenslab/mini-atlas/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/"
ann=pd.read_csv(io.StringIO(requests.get(MA+"data/raw/allen/yao2020/cluster.annotation.csv").text)).sort_values("cluster_id")
ann.to_csv("ann.csv")
print(ann[['cluster_id','cluster_label']].head(70).to_string())
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'remfile'
```

**Agent calls Bash**

```bash
cd  ls -a entries/scala-2021; ls .venv* 2>/dev/null | head; sed -n 1,80p tools/entry.py | grep -n -i "venv\|env" | head
```

```
.
..
README.md
entry.yaml
requirements.in
requirements.lock.txt
scala.py
scala_000008.ipynb
scala_000035.ipynb
3:    python tools/entry.py lock  entries/<name>   # pin the environment
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
25:`run` builds a fresh virtual environment from the lock file and executes each
26:notebook through a Jupyter kernel installed in that environment, in the entry
```

**Agent calls Bash**

```bash
cd  grep -n "venv\|uv " tools/entry.py | head -20; which uv python3.13; cat entries/scala-2021/requirements.in
```

```
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3.13
h5py
igraph
leidenalg
matplotlib
numpy
pandas
pynwb
remfile
requests
scikit-learn
scipy
seaborn
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 venv && uv pip install -q --python venv/bin/python -r entries/scala-2021/requirements.lock.txt 2>&1 | tail -3; ls venv/bin/python
```

```
venv/bin/python
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 900 venv/bin/python - <<'EOF'
import remfile, zipfile, requests, pandas as pd, io, pickle, warnings, numpy as np
z = zipfile.ZipFile(remfile.File("https://zenodo.org/records/5118962/files/reduced-allen-data.zip"))
for zi in z.infolist(): print(zi.filename, zi.file_size)
MA="https://raw.githubusercontent.com/berenslab/mini-atlas/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/"
ann=pd.read_csv(io.StringIO(requests.get(MA+"data/raw/allen/yao2020/cluster.annotation.csv").text)).sort_values("cluster_id")
names=ann.cluster_label.values; names=names[:np.where(names=="Meis2")[0][0]]
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    ref=pickle.loads(z.read("10X_cells_v2_AIBS.pickle"))
stored=list(ref["neurons"]["clusterNames"])
print(len(stored), len(names))
cnt=np.bincount(ref["neurons"]["clusters"].astype(int), minlength=len(stored))
for i,(a,b) in enumerate(zip(stored,names)):
    if a!=b or 'Calb2' in a or 'Calb2' in b: print(i,repr(a),repr(b),cnt[i])
EOF
```

```
10X_cells_v2_AIBS.pickle 517025254
10X_cells_v3_AIBS.pickle 428366681
10X_nuclei_v2_AIBS.pickle 170349035
10X_nuclei_v3_AIBS.pickle 194097431
10X_nuclei_v3_Broad.pickle 806533093
SmartSeq_cells_AIBS.pickle 77039584
SmartSeq_nuclei_AIBS.pickle 43732644
tasic2018.pickle 366569400
88 88
20 'Vip Mybpc1_2' 'Vip Mybpc1_1' 341
21 'Vip Mybpc1_1' 'Vip Mybpc1_2' 1010
22 'Vip Chat_1' 'Vip Mybpc1_3' 502
23 'Vip Mybpc1_3' 'Vip Chat_1' 1556
38 'Sst Calb2' 'Sst Calb2' 657
39 'Sst Pappa' 'Sst Pvalb Calb2' 677
40 'Sst Pvalb Calb2' 'Sst Pappa' 0
69 'L5 PT_1' 'L5 ET_1' 263
70 'L5 PT_2' 'L5 ET_2' 129
71 'L5 PT_3' 'L5 ET_3' 19
72 'L5 PT_4' 'L5 ET_4' 113
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 900 venv/bin/python - <<'EOF'
import remfile, zipfile, pickle, warnings, numpy as np
z = zipfile.ZipFile(remfile.File("https://zenodo.org/records/5118962/files/reduced-allen-data.zip"))
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    ref=pickle.loads(z.read("10X_cells_v2_AIBS.pickle"))
g=ref["neurons"]; genes=list(g["genes"]); cl=g["clusters"].astype(int)
dep=np.asarray(g["counts"].sum(1)).ravel()
mk=[x for x in ["Sst","Pvalb","Calb2","Pappa","Cpa6","Kit","Tshz2","Gpr139","Col6a1","Mybpc1","Chat"] if x in genes]
print(mk)
for c in [20,21,22,23,38,39,40,73,74,75,76,77,78,79,82,83,85,86,87]:
    ind=cl==c
    if ind.sum()==0: print(c,'0 cells'); continue
    X=g["counts"][ind][:,[genes.index(m) for m in mk]].toarray()/dep[ind,None]*1e6
    print(c, ind.sum(), dict(zip(mk, np.log2(X+1).mean(0).round(1))))
EOF
```

```
['Sst', 'Pvalb', 'Calb2', 'Cpa6', 'Kit', 'Tshz2', 'Gpr139', 'Mybpc1', 'Chat']
20 341 {'Sst': np.float64(0.7), 'Pvalb': np.float64(1.4), 'Calb2': np.float64(9.2), 'Cpa6': np.float64(0.7), 'Kit': np.float64(7.5), 'Tshz2': np.float64(0.3), 'Gpr139': np.float64(0.0), 'Mybpc1': np.float64(5.1), 'Chat': np.float64(1.5)}
21 1010 {'Sst': np.float64(0.7), 'Pvalb': np.float64(0.9), 'Calb2': np.float64(2.0), 'Cpa6': np.float64(0.4), 'Kit': np.float64(10.7), 'Tshz2': np.float64(0.3), 'Gpr139': np.float64(0.0), 'Mybpc1': np.float64(4.8), 'Chat': np.float64(0.1)}
22 502 {'Sst': np.float64(0.7), 'Pvalb': np.float64(1.3), 'Calb2': np.float64(1.7), 'Cpa6': np.float64(0.3), 'Kit': np.float64(7.4), 'Tshz2': np.float64(0.5), 'Gpr139': np.float64(0.0), 'Mybpc1': np.float64(1.0), 'Chat': np.float64(0.1)}
23 1556 {'Sst': np.float64(0.7), 'Pvalb': np.float64(0.3), 'Calb2': np.float64(8.1), 'Cpa6': np.float64(0.6), 'Kit': np.float64(2.6), 'Tshz2': np.float64(0.4), 'Gpr139': np.float64(0.0), 'Mybpc1': np.float64(0.2), 'Chat': np.float64(4.3)}
38 657 {'Sst': np.float64(14.9), 'Pvalb': np.float64(1.5), 'Calb2': np.float64(7.6), 'Cpa6': np.float64(0.9), 'Kit': np.float64(0.3), 'Tshz2': np.float64(1.4), 'Gpr139': np.float64(0.0), 'Mybpc1': np.float64(0.1), 'Chat': np.float64(0.0)}
39 677 {'Sst': np.float64(10.0), 'Pvalb': np.float64(5.5), 'Calb2': np.float64(1.9), 'Cpa6': np.float64(0.5), 'Kit': np.float64(1.1), 'Tshz2': np.float64(2.5), 'Gpr139': np.float64(0.0), 'Mybpc1': np.float64(0.1), 'Chat': np.float64(0.0)}
40 0 cells
73 746 {'Sst': np.float64(1.0), 'Pvalb': np.float64(0.2), 'Calb2': np.float64(0.1), 'Cpa6': np.float64(0.7), 'Kit': np.float64(0.2), 'Tshz2': np.float64(14.8), 'Gpr139': np.float64(0.0), 'Mybpc1': np.float64(0.1), 'Chat': np.float64(0.0)}
74 704 {'Sst': np.float64(1.0), 'Pvalb': np.float64(0.3), 'Calb2': np.float64(0.1), 'Cpa6': np.float64(0.7), 'Kit': np.float64(0.2), 'Tshz2': np.float64(14.7), 'Gpr139': np.float64(0.0), 'Mybpc1': np.float64(0.1), 'Chat': np.float64(0.0)}

[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python - <<'EOF'
import yaml
b=yaml.safe_load(open('attempts/scala-2021-03.yaml'))
for o in b['outcomes']:
    if o['claim'] in ('link-features','link-ephys-features','link-cells'):
        print(o['claim'], o['outcome']); print(o['notes']); print(o.get('deviations'))
EOF
```

```
Sat Dec 12 04:45:27 UTC 2026
link-ephys-features reproduced
All 1,328 files match a published row. 1,320 cells (99.40%) agree to a relative 1e-4 on the 28 features other than the rheobase. Of the 8 others, four differ on five or six spike-train features (the AP and ISI Fano factors and coefficients of variation, with spike frequency adaptation, wildness or the maximum AP count), one on the membrane time constant alone, and three on 22 to 25 of the 28 features, including the input resistance, sag ratio, AP threshold and latency. The rheobase agrees in 1,290 cells (97.1%) under the claim seed and in 1,284 to 1,290 under the five seeds; the largest difference is 40 pA.
["The paper's code is run with current numpy, scipy and pandas; np.float and scipy's cumtrapz are renamed and nothing else is changed. The RANSAC fit of the rheobase, unseeded in the code, takes the claim seed."]
link-cells reproduced
All 185 cells match the paper's 34 degree table by cell id and agree on t-type (the files' L5 PT is the table's L5 ET), on layer (the files' inferred_layer against the code's layer from depth and thickness, 9 in L2/3, 175 in L5, 1 in L6) and on soma depth (the files' soma_depth_um), all 100%.
None
link-features reproduced
Over the 184 cells with a published row, the 17 features extracted here correlate with the published ones with Spearman 0.977 to 0.9995. Each of 15 features is identical in 181 of the 184 cells, AP width in 182 and the rheobase in 176.
None
```

**Agent calls Bash**

```bash
grep -n "^def \|^[A-Z_]* = " entries/scala-2021/scala.py | head -60; sed -n 1,60p entries/scala-2021/scala.py
```

```
32:DANDISETS = {"000008": "0.211014.0809", "000035": "0.211014.0808"}
33:MINI_ATLAS = "3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9"
34:RAW = f"https://raw.githubusercontent.com/berenslab/mini-atlas/{MINI_ATLAS}/"
35:API = "https://api.dandiarchive.org/api"
42:LOG_FEATURES = ['AP coefficient of variation', 'ISI coefficient of variation', 'ISI adaptation index',
44:LAYER_BOUNDS = (0.07, 0.29, 0.73)
47:def seed(paper_claim):
51:def rng(claim, offset=0):
56:def list_assets(ds):
66:def version_info(ds, version=None):
70:def s3_url(asset_id):
74:def open_nwb(asset_id):
81:META_FIELDS = ['cell_id', 'slice_id', 'targeted_layer', 'inferred_layer', 'exon_reads', 'intron_reads',
87:def read_cell(nwb):
131:_CODE = None
134:def paper_code():
166:def cell_features(t, V, cur, ransac_seed=None):
181:def rheobase_from_counts(current, spike_count, random_state, start=0.1, end=0.7):
207:def _one_file(args):
249:def extract_dandiset(ds, ransac_seed, paths=None, processes=4):
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 56,270p entries/scala-2021/scala.py
```

```
def list_assets(ds):
    url = f"{API}/dandisets/{ds}/versions/{DANDISETS[ds]}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60).json()
        out += r["results"]
        url = r["next"]
    return pd.DataFrame(out)


def version_info(ds, version=None):
    return requests.get(f"{API}/dandisets/{ds}/versions/{version or DANDISETS[ds]}/info/", timeout=60).json()


def s3_url(asset_id):
    return requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url


def open_nwb(asset_id):
    import h5py, remfile, pynwb
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('earlier-entry/scala_2021_ephys.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    if i in (9,10,15,16,17,18) or 'finding' in str(c.get('metadata',{})) or '1025' in src or 'identical' in src.lower():
        print('### cell',i,c.get('metadata',{}).get('tags')); print(src[:2500])
EOF
```

```
### cell 9 None
The ratio of the two fields lies between 0 and 1 and, cut at the paper's Nissl boundaries, reproduces the
files' own `inferred_layer` for nearly every cell: the fields are a soma depth and a cortical thickness.
The link to the paper's table (below) shows which of the paper's columns they are. The 19 cells where the
two disagree are the layer used in the analyses: the claims file's opening comment defines the layer from
the normalized depth with these boundaries (the targeted layer without a depth), so `scala.cell_table`
computes it from the files' depths, and the files' `inferred_layer` is shown as a variant where a claim
uses the layer.

Duplicates, units across sessions, and the clock. Each file is one cell and one session. Recordings
deposited twice would have identical traces; the next cell compares hashes of the full voltage matrix
and of the first sweep. No unit is followed across sessions here. Sweeps carry no time stamps; the
stimulus and the response share the sample clock within each sweep, which the timing check below tests:
the voltage change at the stimulus onset and offset is regressed on the injected current, at the true
onset and with the stimulus labels shifted by 50 ms.
### cell 10 ['sanity']
dup_all = meta.hash_all.duplicated(keep=False).sum()
dup_first = meta.hash_first.duplicated(keep=False).sum()
print("files sharing an identical voltage matrix with another file:", dup_all, "| sharing an identical first sweep:", dup_first)
dups = scala.duplicate_recordings(meta)
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/scala-2021 && timeout 300 $TMPDIR/venv/bin/python -c "
import scala
a=scala.list_assets('000008'); print(len(a)); print(a.path.head(3).tolist())
ids=['20190731_sample_5','20190731_sample_8','20181116_sample_2','20181116_sample_4','20190829_sample_2','20190829_sample_6','20190128_sample_3','20180215_sample_1','20190222_sample_5','20190625_sample_13']
for i in ids: print(i, a.path[a.path.str.contains(i+'[_.]',regex=True)].tolist(), a['size'][a.path.str.contains(i+'[_.]',regex=True)].tolist())
"
```

```
1328
['sub-mouse-AAYYT/sub-mouse-AAYYT_ses-20180420-sample-2_slice-20180420-slice-2_cell-20180420-sample-2_icephys.nwb', 'sub-mouse-AAYYT/sub-mouse-AAYYT_ses-20180420-sample-3_slice-20180420-slice-3_cell-20180420-sample-3_icephys.nwb', 'sub-mouse-AAYYT/sub-mouse-AAYYT_ses-20180420-sample-4_slice-20180420-slice-4_cell-20180420-sample-4_icephys.nwb']
20190731_sample_5 [] []
20190731_sample_8 [] []
20181116_sample_2 [] []
20181116_sample_4 [] []
20190829_sample_2 [] []
20190829_sample_6 [] []
20190128_sample_3 [] []
20180215_sample_1 [] []
20190222_sample_5 [] []
20190625_sample_13 [] []
```

**Agent calls Bash**

```bash
timeout 900 $TMPDIR/venv/bin/python -c "
import scala, numpy as np, hashlib, warnings, time
warnings.simplefilter('ignore')
a=scala.list_assets('000008')
ids=['20190731_sample_5','20190731_sample_8','20181116_sample_2','20181116_sample_4','20190829_sample_2','20190829_sample_6','20190625_sample_13']
t0=time.time()
for i in ids:
    m=a[a.path.str.contains('cell-'+i.replace('_','-')+'_icephys')]
    print(i, m.path.tolist())
    nwb,io_,f=scala.open_nwb(m.asset_id.iloc[0])
    meta,t,V,cur,si=scala.read_cell(nwb)
    print(meta['cell_id'],meta['subject_id'],meta['slice_id'],meta['RNA_type'],meta['exon_reads'],V.shape,hashlib.sha1(V.tobytes()).hexdigest()[:12], V.min(), V.max(), round(time.time()-t0))
"
```

```
20190731_sample_5 ['sub-mouse-XKIBL/sub-mouse-XKIBL_ses-20190731-sample-5_slice-20190731-slice-5_cell-20190731-sample-5_icephys.nwb']
20190731_sample_5 mouse_XKIBL 20190731_slice_5 Pvalb Il1rapl2 583064 (25000, 80) 0dc5a1a1143f -84.52910929918289 64.3906518816948 6
20190731_sample_8 ['sub-mouse-XKIBL/sub-mouse-XKIBL_ses-20190731-sample-8_slice-20190731-slice-8_cell-20190731-sample-8_icephys.nwb']
20190731_sample_8 mouse_XKIBL 20190731_slice_8 Pvalb Il1rapl2 2231783 (25000, 80) 0dc5a1a1143f -84.52910929918289 64.3906518816948 11
20181116_sample_2 ['sub-mouse-AZZAO/sub-mouse-AZZAO_ses-20181116-sample-2_slice-20181116-slice-2_cell-20181116-sample-2_icephys.nwb']
20181116_sample_2 mouse_AZZAO 20181116_slice_2 Pvalb Il1rapl2 239157 (25000, 80) 79dec6c92df5 -109.0833991765976 38.191888481378555 16
20181116_sample_4 ['sub-mouse-AZZAO/sub-mouse-AZZAO_ses-20181116-sample-4_slice-20181116-slice-2_cell-20181116-sample-4_icephys.nwb']
20181116_sample_4 mouse_AZZAO 20181116_slice_2 Pvalb Gpr149 1795312 (25000, 80) 79dec6c92df5 -109.0833991765976 38.191888481378555 22
20190829_sample_2 ['sub-mouse-AWOAY/sub-mouse-AWOAY_ses-20190829-sample-2_slice-20190829-slice-2_cell-20190829-sample-2_icephys.nwb']
20190829_sample_2 mouse_AWOAY 20190829_slice_2 Lamp5 Slc35d3 2424634 (25000, 80) ff59b839e06c -99.76468235254288 91.54633432626724 27
20190829_sample_6 ['sub-mouse-AWOAY/sub-mouse-AWOAY_ses-20190829-sample-6_slice-20190829-slice-4_cell-20190829-sample-6_icephys.nwb']
20190829_sample_6 mouse_AWOAY 20190829_slice_4 Lamp5 Slc35d3 1431990 (25000, 80) ff59b839e06c -99.76468235254288 91.54633432626724 32
20190625_sample_13 ['sub-mouse-XSGCO/sub-mouse-XSGCO_ses-20190625-sample-13_slice-20190625-slice-8_cell-20190625-sample-13_icephys.nwb']
20190625_sample_13 mouse_XSGCO 20190625_slice_8 Vip Chat_1 1313265 (25000, 74) 6e89e1d3b818 -1025.3567695617676 1025.732398033142 34
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('scala_000008.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    if 'claim:link-ephys-features' in tags or i<6:
        print('### cell',i,tags,c['cell_type']); print(''.join(c['source'])[:2500])
EOF
```

```
### cell 0 [] markdown
# Scala, Kobak et al. (2021) on DANDI:000008: the main data set at room temperature

Paper. Scala F, Kobak D, et al. "Phenotypic variation of transcriptomic cell types in mouse
motor cortex", Nature 598:144-150 (2021), doi:10.1038/s41586-020-2907-3.

Dataset. DANDI:000008, version 0.211014.0809, the version this attempt was asked to use
(doi:10.48324/dandi.000008/0.211014.0809). The paper cites the dandiset without a version. Two
published versions exist, 0.211014.0808 and 0.211014.0809, made two seconds apart, with the same
1,328 assets and the same size; the draft, modified in February 2026, also has the same asset
count and size (printed below). The companion dandiset 000035 (34 degree cohort) is tested in
`scala_000035.ipynb`.

Text the claims were written from. The version of record (Europe PMC PMC8113357): main text,
Methods and figure legends (claims/scala-2021.yaml). The paper's code and preprocessed tables are
the mini-atlas repository at commit 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9.

How the data are read. Each NWB file is fetched from the archive into memory (never written
to disk) and read with h5py and pynwb. The 29 electrophysiological features are extracted with
the paper's own code, read from the mini-atlas repository at the commit above (helper `scala.py`).
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('scala_000008.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'pub =' in s or 'pub=' in s: print(i); print(s[:1500])
EOF
```

```
7
table = scala.mini_atlas_csv("m1_patchseq_meta_data.csv", sep="\t").set_index("Cell")
pub = scala.mini_atlas_csv("m1_patchseq_ephys_features.csv", index_col=0)
print("paper's metadata table:", table.shape, " paper's feature table:", pub.shape)
cells = meta.index
J = meta.join(table, how="left", rsuffix="_t")
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk.py <<'PYEOF'
import json
cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s.strip("\n")})
def code(s, tag=None):
    cells.append({"cell_type": "code", "metadata": {"tags": [tag]} if tag else {}, "execution_count": None, "outputs": [], "source": s.strip("\n")})

md("""
# Earlier findings on DANDI:000008, checked on version 0.211014.0809

This notebook belongs to the reconciliation of attempt scala-2021-03 with the earlier attempt
scala-2021-02 (made on the same version, 0.211014.0809). Eight of the earlier attempt's eleven
findings are reported again by scala-2021-03 and are not repeated here. The three it did not
report (earlier findings 1, 2 and 9) are checked here directly on the files of version
0.211014.0809, one section each, opening with the earlier statement. Files are read from the
archive into memory with the entry's helper `scala.py`; the features are extracted with the
paper's own code, as in `scala_000008.ipynb`.
""")
code("""
import sys, os, warnings
import numpy as np
import pandas as pd
sys.path.insert(0, os.getcwd())
import scala
warnings.filterwarnings("ignore")
pd.set_option("display.width", 200, "display.max_columns", 40)
assets = scala.list_assets("000008")
print("version", scala.DANDISETS["000008"], "| assets:", len(assets))


def load(cell_id):
    \"\"\"Metadata, time, voltage matrix and step currents of the file of one cell (cell_id as 20190731_sample_5).\"\"\"
    m = assets[assets.path.str.contains("cell-" + cell_id.replace("_", "-") + "_icephys")]
    assert len(m) == 1, (cell_id, len(m))
    nwb, io_, fh = scala.open_nwb(m.asset_id.iloc[0])
    meta, t, V, cur, _ = scala.read_cell(nwb)
    fh.close()
    return meta, t, V, cur


pub = scala.mini_atlas_csv("m1_patchseq_ephys_features.csv", index_col=0)
print("paper's feature table:", pub.shape)
""")

md("""
## Earlier finding 1: three pairs of identical recordings

> Three pairs of files hold identical voltage recordings although each pair is two different cells
> of one mouse, with different depths and read counts, two of the pairs from different slices, and
> in one pair different t-types (20190731_sample_5 and 20190731_sample_8; 20181116_sample_2 and
> 20181116_sample_4; 20190829_sample_2 and 20190829_sample_6). The paper's feature table has
> identical values for each pair, so the duplication predates the deposit and the paper analysed
> each recording twice. Which cell each recording belongs to is not recorded.

The cell below reads the six files, compares their voltage and stimulus matrices, and prints what
the files say of each cell, with the paper's feature table rows of each pair.
""")
code("""
PAIRS = [("20190731_sample_5", "20190731_sample_8"), ("20181116_sample_2", "20181116_sample_4"),
         ("20190829_sample_2", "20190829_sample_6")]
rows = []
for a, b in PAIRS:
    ma, _, Va, ca = load(a)
    mb, _, Vb, cb = load(b)
    pa, pb = pub.loc[a].astype(float), pub.loc[b].astype(float)
    print(f"{a} / {b}: voltage matrices {Va.shape} {Vb.shape}, identical {Va.shape == Vb.shape and np.array_equal(Va, Vb)};"
          f" step currents identical {np.array_equal(ca, cb)}; paper's feature rows identical"
          f" {bool(((pa == pb) | (pa.isna() & pb.isna())).all())}")
    for m in (ma, mb):
        rows.append({k: m[k] for k in ["cell_id", "subject_id", "slice_id", "RNA_type", "exon_reads",
                                       "number_of_genes_detected", "cortical_thickness_4x"]})
print(pd.DataFrame(rows).to_string(index=False))
""", "finding-duplicate-recordings")
md("""
The output shows whether each pair still holds one recording under two cells on this version, and
whether the two cells differ in their slice, t-type, reads and depth.
""")

md("""
## Earlier finding 2: three files that do not match the paper's features

> Three files (20190128_sample_3, 20180215_sample_1, 20190222_sample_5) hold other traces than
> the ones the paper's published features were computed from; one of them has 41 sweeps. The
> features of 1,320 files reproduce the published table on every feature but the rheobase, which
> the paper fits with an unseeded random procedure.

The 29 features of the three files are extracted with the paper's code and compared with the
paper's table on the 28 features other than the rheobase (relative 1e-4, as `scala_000008.ipynb`
does for every file). One file the earlier attempt found in agreement, 20190731_sample_5, is
run the same way as a control. The RANSAC seed only affects the rheobase, which is not compared;
it is the claim seed of link-ephys-features, as in `scala_000008.ipynb`.
""")
code("""
SEED = scala.seed("scala-2021/link-ephys-features")
no_rb = [c for c in pub.columns if c != "Rheobase (pA)"]
for cid in ["20190128_sample_3", "20180215_sample_1", "20190222_sample_5", "20190731_sample_5"]:
    m, t, V, cur = load(cid)
    f = pd.Series(scala.cell_features(t, V, cur, ransac_seed=SEED))[no_rb].astype(float)
    p = pub.loc[cid, no_rb].astype(float)
    eq = np.isclose(f, p, rtol=1e-4, atol=0) | (f.isna() & p.isna())
    print(f"{cid}: sweeps {V.shape[1]}, currents {cur.min():.0f} to {cur.max():.0f} pA; features differing from the paper's table "
          f"{int((~eq).sum())} of 28")
    print("   here:     ", {k: round(f[k], 2) for k in ["Input resistance (MOhm)", "AP threshold (mV)", "Max number of APs", "Sag ratio"]})
    print("   published:", {k: round(p[k], 2) for k in ["Input resistance (MOhm)", "AP threshold (mV)", "Max number of APs", "Sag ratio"]})
""", "finding-other-traces")
md("""
The three files differ from the paper's table in most features while the control agrees, so on
this version these files still do not hold the traces the published features were computed from,
as far as the features show; which side holds the right recording the data cannot tell.
""")

md("""
## Earlier finding 9: voltages of about +-1,025 mV in one file

> One file (20190625_sample_13) has voltages of about +-1,025 mV in some sweeps, values outside
> any physiological range.

The cell prints, for this file, the range of each sweep whose values leave -200 to 200 mV.
""")
code("""
m, t, V, cur = load("20190625_sample_13")
print("sweeps:", V.shape[1], "| whole file range (mV):", round(V.min(), 1), round(V.max(), 1))
out = np.flatnonzero((V.min(0) < -200) | (V.max(0) > 200))
print("sweeps with values outside -200 to 200 mV:", len(out))
for j in out:
    print(f"   sweep {j}: step {cur[j]:.0f} pA, range {V[:, j].min():.1f} to {V[:, j].max():.1f} mV,"
          f" samples beyond +-200 mV {int((np.abs(V[:, j]) > 200).sum())} of {len(V)}")
""", "finding-out-of-range-voltage")

md("""
## Summary

| Earlier finding | Checked here | Result on 0.211014.0809 |
|---|---|---|
| 1, identical recordings in three pairs | `finding-duplicate-recordings` | see the output: each pair compared |
| 2, three files that do not match the published features | `finding-other-traces` | see the output: features differing of 28 |
| 9, +-1,025 mV in 20190625_sample_13 | `finding-out-of-range-voltage` | see the output: sweeps outside -200 to 200 mV |

The other earlier findings (3 to 8, 10 and 11) are reported again by scala-2021-03 as its findings
1, 4, 3, 2, 2, 5, 9 and 10, and are shown in `scala_000008.ipynb`.
""")
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
for i, c in enumerate(nb["cells"]):
    c["id"] = f"c{i:02d}"
json.dump(nb, open("earlier_findings.ipynb", "w"), indent=1)
PYEOF
python $TMPDIR/mk.py && ls
```

```
README.md
__pycache__
earlier_findings.ipynb
entry.yaml
requirements.in
requirements.lock.txt
scala.py
scala_000008.ipynb
scala_000035.ipynb
```

**Agent calls Bash**

```bash
rm -rf __pycache__; uv pip install -q --python $TMPDIR/venv/bin/python nbclient ipykernel 2>&1 | tail -2; cp earlier_findings.ipynb $TMPDIR/ef_test.ipynb; cd entries/scala-2021 && time timeout 1200 $TMPDIR/venv/bin/python -c "
import nbformat, nbclient
nb=nbformat.read('$TMPDIR/ef_test.ipynb',4)
nbclient.NotebookClient(nb, timeout=1200, kernel_name='python3', resources={'metadata':{'path':'.'}}).execute()
for c in nb.cells:
    if c.cell_type=='code':
        for o in c.outputs: print(o.get('text', o.get('evalue','')))
"; rm -rf __pycache__
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
version 0.211014.0809 | assets: 1328
paper's feature table: (1328, 29)

20190731_sample_5 / 20190731_sample_8: voltage matrices (25000, 80) (25000, 80), identical True; step currents identical True; paper's feature rows identical True

20181116_sample_2 / 20181116_sample_4: voltage matrices (25000, 80) (25000, 80), identical True; step currents identical True; paper's feature rows identical True

20190829_sample_2 / 20190829_sample_6: voltage matrices (25000, 80) (25000, 80), identical True; step currents identical True; paper's feature rows identical True
          cell_id  subject_id         slice_id       RNA_type  exon_reads  number_of_genes_detected  cortical_thickness_4x
20190731_sample_5 mouse_XKIBL 20190731_slice_5 Pvalb Il1rapl2      583064                      8250                  156.6
20190731_sample_8 mouse_XKIBL 20190731_slice_8 Pvalb Il1rapl2     2231783                     11092                  217.1
20181116_sample_2 mouse_AZZAO 20181116_slice_2 Pvalb Il1rapl2      239157                     11303                  118.7
20181116_sample_4 mouse_AZZAO 20181116_slice_2   Pvalb Gpr149     1795312                      9820                  312.9
20190829_sample_2 mouse_AWOAY 20190829_slice_2  Lamp5 Slc35d3     2424634                      8587                  284.4
20190829_sample_6 mouse_AWOAY 20190829_slice_4  Lamp5 Slc35d3     1431990                      8557                  380.5

20190128_sample_3: sweeps 41, currents -200 to 600 pA; features differing from the paper's table 25 of 28
   here:      {'Input resistance (MOhm)': np.float64(170.93), 'AP threshold (mV)': np.float64(-38.78), 'Max number of APs': np.float64(153.0), 'Sag ratio': np.float64(1.07)}
   published
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='/tmp/x'
import os
s=open(os.environ['TMPDIR']+'/mk.py').read()
old='''for j in out:
    print(f"   sweep {j}: step {cur[j]:.0f} pA, range {V[:, j].min():.1f} to {V[:, j].max():.1f} mV,"
          f" samples beyond +-200 mV {int((np.abs(V[:, j]) > 200).sum())} of {len(V)}")'''
new='''beyond = (np.abs(V[:, out]) > 200).sum(0)
print(f"   sweeps {out.min()} to {out.max()}, steps {cur[out].min():.0f} to {cur[out].max():.0f} pA; samples beyond +-200 mV per sweep"
      f" {beyond.min()} to {beyond.max()} of {len(V)} (median {int(np.median(beyond))})")
print("   the last sweep inside -200 to 200 mV:", out.min() - 1, f"(step {cur[out.min() - 1]:.0f} pA, range {V[:, out.min() - 1].min():.1f}"
      f" to {V[:, out.min() - 1].max():.1f} mV)")'''
assert old in s; s=s.replace(old,new)
s=s.replace('''The output shows whether each pair still holds one recording under two cells on this version, and
whether the two cells differ in their slice, t-type, reads and depth.''','''Result: on version 0.211014.0809 each of the three pairs holds identical voltage matrices (25,000
samples by 80 sweeps) and identical step currents, and the paper's feature table has identical rows
for each pair, while the two cells of each pair differ in exon reads, genes detected and depth, two
pairs come from different slices, and 20181116_sample_2 and 20181116_sample_4 have different
t-types (Pvalb Il1rapl2 and Pvalb Gpr149). The earlier finding is still present.''')
s=s.replace('''The three files differ from the paper's table in most features while the control agrees, so on
this version these files still do not hold the traces the published features were computed from,
as far as the features show; which side holds the right recording the data cannot tell.''','''Result: the three files differ from the paper's table in 25, 22 and 25 of the 28 features, and
20190128_sample_3 has 41 sweeps (steps up to 600 pA), while the control agrees on all 28. On
version 0.211014.0809 these three files still hold traces other than the ones the published
features were computed from; which of the two is the cell's recording the data cannot tell.''')
s=s.replace('''The cell prints, for this file, the range of each sweep whose values leave -200 to 200 mV.
""")''','''The cell prints, for this file, the sweeps whose values leave -200 to 200 mV.
""")''')
s=s.replace('''""", "finding-out-of-range-voltage")
''','''""", "finding-out-of-range-voltage")
md("""
Result: on version 0.211014.0809, 42 of the 74 sweeps of 20190625_sample_13 (sweeps 32 to 73,
steps 440 to 1,260 pA) reach -1025.4 and 1025.7 mV, in all but a few samples from sweep 33 on.
The earlier finding is still present.
""")
''')
s=s.replace('''| 1, identical recordings in three pairs | `finding-duplicate-recordings` | see the output: each pair compared |
| 2, three files that do not match the published features | `finding-other-traces` | see the output: features differing of 28 |
| 9, +-1,025 mV in 20190625_sample_13 | `finding-out-of-range-voltage` | see the output: sweeps outside -200 to 200 mV |''','''| 1, identical recordings in three pairs | `finding-duplicate-recordings` | still present: all three pairs identical |
| 2, three files that do not match the published features | `finding-other-traces` | still present: 25, 22 and 25 of 28 features differ |
| 9, +-1,025 mV in 20190625_sample_13 | `finding-out-of-range-voltage` | still present: 42 of 74 sweeps |''')
open(os.environ['TMPDIR']+'/mk.py','w').write(s)
EOF
python $TMPDIR/mk.py; grep -c "Result" earlier_findings.ipynb
```

```
4
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/scala-2021/entry.yaml",
 "old_string": "  runtime_minutes: 6\nhelpers:",
 "new_string": "  runtime_minutes: 6\n- path: earlier_findings.ipynb\n  title: Earlier findings of scala-2021-02 not reported again, checked on DANDI:000008 version 0.211014.0809\n  runtime_minutes: 2\nhelpers:"
}
```

```
The file entries/scala-2021/entry.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py lock entries/scala-2021 2>&1 | tail -3; git diff --stat; python tools/entry.py check entries/scala-2021 2>&1 | tail -15
```

```
Sat Dec 12 04:48:28 UTC 2026
wrote scala-2021/requirements.lock.txt (Python 3.13, with hashes)
 entries/scala-2021/entry.yaml | 3 +++
 1 file changed, 3 insertions(+)
error: entries/scala-2021/earlier_findings.ipynb: no code cell tagged `sanity` (the data check; see docs/protocol.md)
1 error(s)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import os
f=os.environ['TMPDIR']+'/mk.py'; s=open(f).read()
old='''print("paper's feature table:", pub.shape)
""")'''
assert old in s
s=s.replace(old,'''print("paper's feature table:", pub.shape)
""", "sanity")''')
open(f,'w').write(s)
EOF
cd entries/scala-2021 && python $TMPDIR/mk.py && cd ../.. && python tools/entry.py check entries/scala-2021 2>&1 | tail -15
```

```
0 error(s)
```

**Agent calls Bash**

```bash
python tools/entry.py run --help 2>&1 | head -20; grep -n "add_argument" tools/entry.py | head -20
```

```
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

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='reconciliation': print(path+'/'+k); print(json.dumps(v,indent=1)[:6000])
            find(v,path+'/'+k)
find(s)
props=s.get('properties',{})
f=props.get('findings',{})
print(json.dumps(f,indent=1)[:3000])
EOF
```

```
/properties/reconciliation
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
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^[a-z_]*:" attempts/scala-2021-03.yaml; grep -n "Question for the authors on Fig. 4a" -A8 attempts/scala-2021-03.yaml | head -20
```

```
1:schema_version: 3
2:id: scala-2021-03
3:datasets:
14:paper: doi:10.1038/s41586-020-2907-3
15:date: 2026-12-11
16:entry: scala-2021
17:provenance:
28:inputs:
49:outcomes:
565:findings:
690:verifications:
685:  statement: Question for the authors on Fig. 4a, 5c and 5d. These findings are shown only as colour overlays on
686-    the reference t-SNE. What measure supports "decreasing towards Vip Gpc3" (Fig. 4a), "close to the boundary
687-    with Vip Sncg" (Fig. 5c) and "grouped in one part of the landscape" (Fig. 5d)? On these data the readings
688-    based on embedding position hold and those based on transcriptomic distance or grouping tests do not, or only
689-    under some seeds.
690-verifications:
691-- date: '2026-12-11'
692-  kind: agent
693-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('earlier-entry/scala_2021_transcriptomics.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); tags=c.get('metadata',{}).get('tags',[])
    if 'scala.reference(' in s or any('fig4c' in t or 'fig5d' in t for t in tags):
        print('### cell',i,tags); print(s[:1500])
EOF
```

```
### cell 3 []
assets = scala.list_assets()
t = time.time()
meta, feats, stim, binned, errors = scala.load_all(assets, workers=8)
print(f"read and extracted {len(meta)} files in {(time.time() - t) / 60:.1f} min; errors: {len(errors)}")
tab = scala.paper_meta_table()
excluded = set(tab.index[tab["Exclusion reasons"].notna()])
dups = scala.duplicate_recordings(meta)
dropped = list(dups.cell_id[~dups.kept])
t = scala.cell_table(meta, feats, excluded, drop=dropped)       # each recording once
t_paper = scala.cell_table(meta, feats, excluded)                # all cells, as the paper
X17 = scala.features17(t)
S = scala.standardized17(X17)
S_paper = scala.standardized17(scala.features17(t_paper))
ex, it, gl = scala.patchseq_counts()
ref = scala.reference("10X_cells_v2_AIBS")
names, _ = scala.reference_names()
fams = scala.family_of_type(names)
rnaseqTools = scala.paper_module("rnaseqTools")
### cell 12 ['claim:fig4c-distance-correlation']
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/pilot-notes.md | head -80
```

```
1:# Pilot notes
16:## Protocol pilot-3 (2026-10-13)
59:## Protocol pilot-4 (2026-10-14)
88:## Protocol pilot-5 (2026-10-14)
113:## Protocol pilot-6 (2026-10-14), at the end of the pilot
138:## After the pilot: the first batch (2026-10-14)
156:## Protocol pilot-7 (2026-10-15): data in other archives
218:## Protocol pilot-8 (2026-10-19): the paper's own words
281:## Protocol pilot-9 (2026-10-20): the full text or nothing
320:## Protocol pilot-10 (2026-10-20): the reader and the author
381:## Protocol pilot-12 (2026-10-27): blind repeat attempts
403:## Protocol pilot-13 (2026-10-31): a notebook may take an hour
414:## Protocol pilot-14 (2026-11-09): papers first, and every dataset a paper rests on
```

**Agent calls Bash**

```bash
sed -n 381,2000p docs/pilot-notes.md; ls docs/pilot-notes
```

```
## Protocol pilot-12 (2026-10-27): blind repeat attempts

A repeat attempt used to start from the attempt before it: its author read the
earlier record, edited the earlier entry in place, and said for each earlier
finding whether it was fixed, with the earlier outcome next to each new one.
That anchored it. An error in the earlier attempt was re-checked, not
questioned; a problem the earlier attempt missed was less likely to be looked
for; and two attempts on the same version could not be counted as two
readings, which the registry's paper needs to measure how far results repeat
(the attempts on 001754 are the example: attempt 03 marks each of its findings
"still present" or "new").

Now the author's runs are blind to earlier attempts (`tools/blind.sh` takes
them, and the history, out of the checkout), and a separate run, `reconcile`,
compares the verified attempt with the one before it, in a structured
`reconciliation` block: each earlier finding fixed, partly fixed, still present
or not checked, with a pointer to the new finding; findings the blind attempt
missed but the comparison found are marked `found: on_prompt`; outcomes that
differ get a reason. Finding statements no longer carry the comparison in
their opening words.
[... 473 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "pilot-1[15-9]\|pilot-20" docs/*.md README.md tools/bump_protocol.sh 2>/dev/null | cut -c1-250 | head -30; cat protocol.lock | head
```

```
docs/protocol.md:3:Version: `pilot-20`. Record this version in the attempt's provenance.
docs/protocol.md:618:  Attempts made before `pilot-20` could also record a check that passed, as
docs/protocol.md:622:  Attempts made before `pilot-19` were not asked for a finding's code or
docs/protocol.md:626:  Attempts made before `pilot-18` did not rate their findings. A later review
v0.1.12
```

**Agent calls Bash**

```bash
ls claims | grep -i -E "scala|000008|000035"; ls questions | grep -i -E "scala|000008"; grep -rln "scala-2021" docs/pilot-notes/ | head; head -50 docs/pilot-notes/scala-2021-02.md
```

```
scala-2021
scala-2021.yaml
scala-2021.yaml
docs/pilot-notes/scala-2021-01.md
# 000008, Scala et al. 2021

Eleven claims reproduced, four partially, one not reproduced and none blocked
on the dandiset, with nine more reproduced and two blocked that also use the
paper's data from outside the dandiset. It pins version 0.211014.0809, the
latest published version, as the paper cites none; version 0.211014.0808 has
the same 1,328 assets. The author put one question to a reader, on reading (b)
of `fig5d-sst-pvalb-calb2-firing`, where with 1,000 permutations the random
seed decided the result. The answer, which notes that the paper has no test
for Fig. 5d, made the p-value exact when there are at most 1,000,000 subsets
and otherwise estimated from 100,000, with the upper bound of the 95%
Clopper-Pearson interval also below 0.05, and the claim moved from blocked to
reproduced (p = 0.0485, bound 0.0499 with seed 55; exact p = 0.0497), though
with any of five other seeds (56 to 60) it would have stayed blocked. Round 1
gave its own outcome for each claim from the notebooks with their conclusions
and summaries removed and agreed with 32 of 35. It gave `cohort-cells-mice` as
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
tail -5 attempts/scala-2021-03.yaml; grep -n "on_prompt" -r attempts/*.yaml | head -3; grep -l "^reconciliation:" attempts/*.yaml | head -2
```

```
thickness values in cell 9 range from 16.5 to 675.1, which a careful user might question, but it would keep
      it critical.
    response: The finding cell (finding-thickness-fields) now prints the comparison of the fields' ratio with the
      paper's normalized depth (322 of 1,283 cells differ by more than 0.01, up to 0.443), so every number in the
      statement is shown in the cell the finding names. Severity kept at critical, as the verifier agreed.
attempts/amjad-2025-02.yaml:288:  found: on_prompt
attempts/arbabi-2023-02.yaml:477:  found: on_prompt
attempts/arbabi-2023-02.yaml:487:  found: on_prompt
attempts/amjad-2025-02.yaml
attempts/arbabi-2023-02.yaml
```

**Agent calls Bash**

```bash
sed -n 470,500p attempts/arbabi-2023-02.yaml; sed -n '/^reconciliation:/,$p' attempts/arbabi-2023-02.yaml | head -40
```

```
weeks to days as "9 wks" to P90 and "6 wks" to P60, where 9 and 6 weeks are 63 and 42 days. It touches 15 of the
    Gouwens cells and the variance partition of Figure 2F; with the correct days every share changes by at most 0.01
    percentage points, and age explains 0.03% either way.
  notebook: gouwens_models.ipynb
  output: claim:fig2f-gouwens-variance-partition
- kind: code_mismatch
  about: paper
  found: on_prompt
  statement: For each term's share of variance (Figure 2F and Figure S5E) the Methods compare the full model with a reduced
    model in which the term "was replaced by a random intercept", but 2-variable-analysis.Rmd (lines 278 and 509) and 2-variable-analysis-scala.Rmd
    (line 252) at bb5c0e2 build the reduced model with gsub(V, "1", form_full), which drops the term. The published t-type
    values follow the code (2.40% for the human cells and 3.55% for the Scala GABAergic cells, where the Methods' reading
    gives 2.36% and 3.60%).
  notebook: earlier_findings.ipynb
  output: finding-earlier-3
- kind: code_mismatch
  about: paper
  found: on_prompt
  statement: 4a-ephys-analysis-scala.Rmd at bb5c0e2 (lines 256 and 266) passes REML = FALSE to tidy() after lmer() has closed,
    so the Scala electrophysiology models of Figure S7 are REML fits, while 4a-ephys-analysis.Rmd fits the Berg and Gouwens
[... 51 more lines not kept]
```

**Agent**

Now I'll write the three on-prompt findings and the reconciliation block.

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/scala-2021-03.yaml'
s=open(p).read()
new_findings='''- kind: other
  about: data
  severity: critical
  found: on_prompt
  datasets:
  - '000008'
  statement: Three pairs of files hold identical voltage matrices and step currents although each pair is two different
    cells of one mouse (20190731_sample_5 and 20190731_sample_8; 20181116_sample_2 and 20181116_sample_4; 20190829_sample_2
    and 20190829_sample_6). The two cells of each pair differ in exon reads, genes detected and depth, two of the pairs are
    from different slices, and 20181116_sample_2 and 20181116_sample_4 have different t-types (Pvalb Il1rapl2 and Pvalb
    Gpr149). The paper's feature table has identical rows for each pair. Which cell each recording belongs to is not
    recorded.
  notebook: earlier_findings.ipynb
  output: finding-duplicate-recordings
- kind: other
  about: data
  severity: minor
  found: on_prompt
  datasets:
  - '000008'
  statement: The files 20190128_sample_3, 20180215_sample_1 and 20190222_sample_5 give features that differ from the
    paper's published feature table in 25, 22 and 25 of the 28 features other than the rheobase, where 1,320 of the
    1,328 files agree with it on all 28; 20190128_sample_3 has 41 sweeps, with steps up to 600 pA. These files hold other
    traces than the ones the paper's features were computed from, and which is the cell's recording is not recorded.
  notebook: earlier_findings.ipynb
  output: finding-other-traces
- kind: other
  about: data
  severity: minor
  found: on_prompt
  datasets:
  - '000008'
  statement: The file 20190625_sample_13 holds voltages of -1025.4 and 1025.7 mV in 42 of its 74 sweeps (steps of 440
    to 1,260 pA), in nearly every sample from sweep 33 on, values outside any physiological range.
  notebook: earlier_findings.ipynb
  output: finding-out-of-range-voltage
verifications:
'''
assert s.count('\nverifications:\n')==1
s=s.replace('\nverifications:\n','\n'+new_findings,1)
open(p,'w').write(s)
EOF
python -c "
import yaml;d=yaml.safe_load(open('attempts/scala-2021-03.yaml'));print(len(d['findings']))"
```

```
17
```

**Agent calls Bash**

```bash
cat >> attempts/scala-2021-03.yaml <<'EOF'
reconciliation:
  earlier: scala-2021-02
  date: '2026-12-12'
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 15
    note: scala-2021-03 did not report it. On 0.211014.0809 the three pairs still hold identical voltage matrices (25,000
      samples by 80 sweeps) and step currents, and the paper's feature table has identical rows for each pair
      (earlier_findings.ipynb, finding-duplicate-recordings), so it is added as finding 15.
  - finding: 2
    status: still_present
    now: 16
    note: scala-2021-03 saw the three files in its link-ephys-features notes (three cells differ on 22 to 25 of 28 features)
      but did not record a finding. Extracted again with the paper's code they differ in 25, 22 and 25 of 28 features, against
      0 for a control file (earlier_findings.ipynb, finding-other-traces), so it is added as finding 16.
  - finding: 3
    status: still_present
    now: 1
    note: Finding 1 reports the same two fields, cortical_thickness_4x holding the soma depth and cortical_thickness_um the
      thickness in 4x units, and finding 2 that the µm depths are not in the files. The empty soma_depth_um field of 43 files
      is not mentioned again.
  - finding: 4
    status: still_present
    now: 4
    note: Finding 4 reports the same voltages declared in volts with conversion 1 but holding mV, and currents declared in
      amperes but holding pA.
  - finding: 5
    status: still_present
    now: 3
    note: Finding 3 reports the same NaN starting time of every sweep and the single series of steps in each file, so the
      intervals and the repeated series of the Methods are not in the files.
  - finding: 6
    status: still_present
    now: 2
    note: Finding 2 reports that the five cells the paper excludes are not marked in the files (1,231 cells with a t-type
      against the paper's 1,227), and finding 8 the older PT name for the ET t-types and family.
  - finding: 7
    status: still_present
    now: 2
    note: Finding 2 reports that the hold time and cDNA yield are not in the files of 000008 and come only from the paper's
      table.
  - finding: 8
    status: still_present
    now: 5
    note: Finding 5 reports the same departures from the -200 to 1,380 pA steps, with the same counts (1,183 files start at
      -200 pA and 1,216 stay at or below 1,380 pA, 146 departing in all, many from -100 to 1,480 pA, one to 1,780 pA).
  - finding: 9
    status: still_present
    now: 17
    note: scala-2021-03 printed the range -1,025 to 1,026 mV only as evidence of the unit in finding 4. In 20190625_sample_13,
      42 of 74 sweeps (steps 440 to 1,260 pA) reach -1025.4 and 1025.7 mV (earlier_findings.ipynb,
      finding-out-of-range-voltage), so it is added as finding 17.
  - finding: 10
    status: still_present
    now: 9
    note: Finding 9 reports the same mouse with Scnn1a-Tg3-Cre/Ai9 and the 26 wild-type mice of the files against the 27
      of the Methods.
  - finding: 11
    status: still_present
    now: 10
    note: Finding 10 reports the same AP threshold of -40.18 mV in the Extended Data Fig. 4 legend against -43.18 mV from
      the code's table and the file, and the sag time in ms where the code computes s.
  outcomes:
  - claim: stimulus-protocol
    earlier: partially_reproduced
    cause: label
    note: The numbers are the same (all steps 600 ms in 20 pA increments, 1,182 or 1,183 of 1,328 cells, 89.0%, conforming
      on the steps, no sweep start times and no second series). scala-2021-02 judged conformance on the steps alone, as a
      deviation, and gave partially_reproduced; scala-2021-03 blocked the claim as data_missing because the criterion's
      80% share is of cells conforming on steps and intervals, and the intervals cannot be read.
    supports: blocked
    confidence: medium
  - claim: fig4c-distance-correlation
    earlier: reproduced
    cause: error
    error_in: this
    note: scala.py reference_10x and scala_000008.ipynb cell 90 keep the clusterNames stored in 10X_cells_v2_AIBS.pickle,
      which are out of order against the cluster ids (indices 20 to 23, 39 and 40, and 69 to 87), where the code's
      allen-data-preprocess.ipynb cell 14 and scala-2021-02's scala.reference rename them from cluster.annotation.csv; a
      check of markers shows the renamed labels are right (cluster 39, 677 cells, expresses Sst and Pvalb, and clusters 73
      to 76 express Tshz2, the NP marker). With the stored names Sst Pvalb Calb2 has no reference cells and several CT
      and NP types get another type's expression, giving 187 pairs and r = 0.510, where the right names give 50 t-types,
      200 pairs and r = 0.597. Findings 11 and 12 of scala-2021-03 rest on the same misnaming.
    supports: reproduced
    confidence: high
  - claim: fig5d-sst-pvalb-calb2-firing
    earlier: reproduced
    cause: random
    note: Both find the same 26 cells, the same reading (a) (Spearman 0.363) and the same exact p of reading (b) over all
      10,400,600 subsets (0.0497 and 0.04969). The criterion decides on 100,000 random subsets, which gave p = 0.0485 with
      a Clopper-Pearson bound of 0.0499 under the earlier attempt's seed 55 and p = 0.0498 with a bound of 0.0512 under this
      attempt's claim seed, so (b) held in one and not the other; under the other seeds of each attempt the bound lies on
      both sides of 0.05.
    confidence: high
  protocol: The pilot notes have sections for pilot-12, pilot-13 and pilot-14 after pilot-10. Pilot-12 made repeat attempts
    blind and added this reconciliation, so scala-2021-03 was written without scala-2021-02 and three of the earlier
    findings it did not report were checked here and added on prompt. Pilot-13 raised the notebook limit to 60 minutes;
    the main notebook of scala-2021-03 runs in about 25 minutes and no claim of either attempt was blocked for time.
    Pilot-14 filed records by paper, with one claims file across 000008 and 000035, so scala-2021-03 tested the 34 degree
    cohort on 000035 (link-cells, link-features and six ed6 claims) where scala-2021-02, on 000008 alone, blocked
    ed6-physiological-temperature, and the claims file was written again, with 48 claims against 35, 34 of them shared.
    The later versions have no section in the pilot notes; from the protocol, pilot-18 to pilot-20 made findings carry a
    severity, the cell that shows them and the versions seen, and left passed checks out of the findings, so
    scala-2021-03's findings are rated in the record while scala-2021-02's were rated afterwards under findings_review.
    The seed rule (the claim's crc32 seed and four more) also came after pilot-10; it set the seed that decided reading
    (b) of fig5d-sst-pvalb-calb2-firing, where scala-2021-02 had chosen 55.
EOF
grep -n ": " attempts/scala-2021-03.yaml | sed -n '/^7[0-9][0-9]:/p' | grep -v -E "^[0-9]+: *(- )?[a-z_]+: " | head; python tools/entry.py check entries/scala-2021 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
n=$(grep -n "^reconciliation:" attempts/scala-2021-03.yaml | cut -d: -f1); awk -v n=$n 'NR>=n' attempts/scala-2021-03.yaml | grep -n ": .*: \|^ *[^-a-z ].*: " | head; grep -n "found: on_prompt" -B3 -A12 attempts/scala-2021-03.yaml | grep -E "[a-z]: .*: " | head; grep -c "—" attempts/scala-2021-03.yaml; grep -n -i "rather" entries/scala-2021/earlier_findings.ipynb; date -u
```

```
0
Sat Dec 12 04:50:50 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "too_large\|not_runnable" attempts/scala-2021-0[23].yaml | head; python - <<'EOF'
p='attempts/scala-2021-03.yaml'; s=open(p).read()
old='''so (b) held in one and not the other; under the other seeds of each attempt the bound lies on
      both sides of 0.05.'''
new='''so (b) held in one and not the other; of the nine other seeds the two tried, one gives a bound
      below 0.05 and eight above.'''
assert old in s; open(p,'w').write(s.replace(old,new))
EOF
```

```
attempts/scala-2021-03.yaml:398:  blocked_by: not_runnable
attempts/scala-2021-03.yaml:958:    response: Kept as blocked with not_runnable; the claim is data elsewhere, so data_missing does not apply, and
```

**Agent calls Bash**

```bash
sed -n 390,402p attempts/scala-2021-03.yaml
```

```
six references of the Allen Institute and 16 in the Broad 10x v3 nuclei (finding 11), so in the six no cell
    can be assigned to it. Nothing in the dandisets bears on this claim (data elsewhere).
  deviations:
  - The reduced references of Zenodo record 5118962 are used, as the code reads them, not the full data sets of
    GEO or NeMO. The assignments are the cluster of the highest correlation (the code's m1ass); the code's
    bootstrap, which changes neither the correlations nor that cluster, is not run.
- claim: morph-reconstructions
  outcome: blocked
  blocked_by: not_runnable
  notebook: scala_000008.ipynb
  output: claim:morph-reconstructions
  notes: The SWC files are at the Brain Image Library, which the runner could not reach (the connection failed
    in each run, and again from outside the notebook during the revision); the count the criterion asks for
```

**Agent**

Record written and the check passes. Now the full lock/check/run of the entry, about 35 minutes.

**Agent calls Bash**

```bash
time python tools/entry.py all entries/scala-2021 2>&1 | tail -25
```

```
Installed kernelspec registry-scala-2021 in executed/scala-2021/.venv/share/jupyter/kernels/registry-scala-2021
0 error(s)
pass  scala_000008.ipynb  (2064 s)
pass  scala_000035.ipynb  (453 s)
pass  earlier_findings.ipynb  (60 s)

real	43m9.491s
user	124m35.369s
sys	1m9.139s
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('executed/scala-2021/earlier_findings.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]): print(''.join(o.get('text','')) or o.get('evalue',''))
EOF
git status --short | grep -v "^?? \.\(bash\|z\|profile\|gitconfig\|idea\|mcp\|ripgrep\|vscode\)"; date -u
```

```
version 0.211014.0809 | assets: 1328
paper's feature table: (1328, 29)

20190731_sample_5 / 20190731_sample_8: voltage matrices (25000, 80) (25000, 80), identical True; step currents identical True; paper's feature rows identical True

20181116_sample_2 / 20181116_sample_4: voltage matrices (25000, 80) (25000, 80), identical True; step currents identical True; paper's feature rows identical True

20190829_sample_2 / 20190829_sample_6: voltage matrices (25000, 80) (25000, 80), identical True; step currents identical True; paper's feature rows identical True
          cell_id  subject_id         slice_id       RNA_type  exon_reads  number_of_genes_detected  cortical_thickness_4x
20190731_sample_5 mouse_XKIBL 20190731_slice_5 Pvalb Il1rapl2      583064                      8250                  156.6
20190731_sample_8 mouse_XKIBL 20190731_slice_8 Pvalb Il1rapl2     2231783                     11092                  217.1
20181116_sample_2 mouse_AZZAO 20181116_slice_2 Pvalb Il1rapl2      239157                     11303                  118.7
20181116_sample_4 mouse_AZZAO 20181116_slice_2   Pvalb Gpr149     1795312                      9820                  312.9
20190829_sample_2 mouse_AWOAY 20190829_slice_2  Lamp5 Slc35d3     2424634                      8587                  284.4
20190829_sample_6 mouse_AWOAY 20190829_slice_4  Lamp5 Slc35d3     1431990                      8557                  380.5

20190128_sample_3: sweeps 41, currents -200 to 600 pA; features differing from the paper's table 25 of 28
   here:      {'Input resistance (MOhm)': np.float64(170.93), 'AP threshold (mV)': np.float64(-38.78), 'Max number of APs': np.float64(153.0), 'Sag ratio': np.float64(1.07)}
   published: {'Input resistance (MOhm)': np.float64(178.61), 'AP threshold (mV)': np.float64(-27.58), 'Max number of APs': np.float64(78.0), 'Sag ratio': np.float64(1.15)}

[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
rm -f earlier-entry/*; ls -A earlier-entry scripts | head; python tools/entry.py check entries/scala-2021 2>&1 | tail -2
```

```
scripts

earlier-entry:
0 error(s)
```

**Agent**

The reconciliation block is written in `attempts/scala-2021-03.yaml`. `python tools/entry.py all entries/scala-2021` ran all three notebooks without errors and the check passes. Nothing is committed.

The blind attempt has a mistake that matters beyond one claim. It read the 10x v2 reference with the cluster names stored in its pickle file, and those are in the wrong order. Its fig4c outcome, its findings 11 and 12, and possibly other claims that use the reference rest on wrong labels.

**1. Blind.** Yes, `blind: true`. The audit printed four lines. Three are the protocol's own link to the pilot notes, and the fourth is the author writing its own record, which contains the run URL. Nothing else in the author transcripts refers to an earlier attempt or its entry.

**2. Earlier findings (scala-2021-02)**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Three pairs of files hold identical recordings | still_present (added on prompt, critical) | 15 |
| 2 | Three files don't match the paper's features | still_present (added on prompt, minor) | 16 |
| 3 | The two thickness fields are swapped and in 4x units; no µm depths | still_present | 1 |
| 4 | Voltages labelled volts hold mV; currents labelled amperes hold pA | still_present | 4 |
| 5 | No sweep start times; no repeated series | still_present | 3 |
| 6 | The five excluded cells are not marked; old "PT" name | still_present | 2 (and 8) |
| 7 | Hold time and cDNA yield are missing | still_present | 2 |
| 8 | Steps depart from the Methods' -200 to 1,380 pA | still_present | 5 |
| 9 | Voltages near ±1,025 mV in 20190625_sample_13 | still_present (added on prompt, minor) | 17 |
| 10 | Scnn1a mouse and 27 vs 26 wild-type mice | still_present | 9 |
| 11 | Wrong AP threshold in the Ext. Data Fig. 4 legend | still_present | 10 |

The new notebook `entries/scala-2021/earlier_findings.ipynb` checks findings 1, 2 and 9 on 0.211014.0809:
- **Finding 1:** all three pairs are still identical.
- **Finding 2:** the three files differ from the paper's table in 25, 22 and 25 of 28 features, against 0 for a control file.
- **Finding 9:** 42 of the 74 sweeps reach ±1,025 mV.

I added the notebook to `entry.yaml`.

**3. New findings of scala-2021-03:** 6, 7, 11, 12, 13 and 14. Findings 11 and 12 are artifacts of the naming mistake described under fig4c below.

**4. Outcomes that differ**
- **stimulus-protocol** (earlier partially_reproduced, now blocked). Cause is `label`. Both have the same numbers: 89.0% of cells conform on the steps, and there is no interval timing. The earlier attempt judged on the steps alone. This one blocked the claim because the criterion's 80% share needs the intervals. The evidence supports blocked (medium confidence).
- **fig4c-distance-correlation** (earlier reproduced, now not_reproduced). Cause is `error`, in this attempt.
  - The pickle `10X_cells_v2_AIBS.pickle` stores its cluster names in the wrong order for cluster ids 20 to 23, 39 and 40, and 69 to 87. The paper's code and the earlier attempt rename the clusters from `cluster.annotation.csv`; this attempt did not.
  - I checked marker genes. Cluster 39 (677 cells) expresses Sst and Pvalb, and clusters 73 to 76 express Tshz2, the NP marker. Both match the renamed labels.
  - With the stored names, Sst Pvalb Calb2 has no reference cells, giving 187 pairs and r = 0.510. With the right names, the earlier attempt got 200 pairs and r = 0.597.
  - The evidence supports reproduced (high confidence).
- **fig5d-sst-pvalb-calb2-firing** (earlier reproduced, now blocked). Cause is `random`.
  - Both attempts have the same cells and reading (a), and the same exact p of reading (b), 0.0497.
  - The criterion decides on 100,000 random subsets. Under the earlier seed 55 the bound was 0.0499, under this attempt's seed 0.0512.
  - I left out `supports`: the criterion's estimate and the exact p point different ways.

**5. What did not fit the protocol**
- `docs/pilot-notes.md` has sections only for pilot-12, 13 and 14 after pilot-10. The `protocol` note takes what changed in pilot-18 to pilot-20 from the text of `protocol.md`. The pilot notes never say when the seed rule came in, though it decided fig5d.
- The prompt said the earlier attempt's files were already in `earlier-entry/`, but the folder was empty. I filled it from `git show` and emptied it again afterwards.
- The naming mistake reaches beyond fig4c, and the reconcile step cannot change the blind attempt's findings or notes. Findings 11 and 12 are wrong as stated: with the right names the reference has 677 Sst Pvalb Calb2 cells, and the code's last five clusters are the L6b types. Other claims that use reference names may be affected too: ed2-smartseq-similarity cites finding 11, and ed7-within-families, fig4d-it-depth, fig4b-sst-rebound and ed6-sst-transcriptomic-distance may also be affected. They need a later attempt or a correction.
- The three findings added on prompt were never seen by a verifier. That includes finding 15, the duplicated recordings, rated critical; the site only shows a critical rating that a verifier agreed with.

## End of run

60 turns, 54 minutes, $3.03 at API prices, result: success.
