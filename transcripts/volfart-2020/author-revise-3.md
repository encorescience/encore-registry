# volfart-2020 · author-revise-3 · run 51908448016

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head; ls -R entries/volfart-2020 | head -60; ls transcripts/volfart-2020; cat transcripts/volfart-2020/verifier-3-report.md; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Sat Dec 26 06:38:02 UTC 2026
b222eed7 Agent run on volfart-2020: verifier-3 (success)
entries/volfart-2020:
README.md
entry.yaml
facename.py
reproduce_volfart_2020.ipynb
requirements.in
requirements.lock.txt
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
[... 56 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ea3def0-6abf-4f82-8c39-cc9416351984/tool-results/bqn16qk76.txt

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
cat entries/volfart-2020/README.md; wc entries/volfart-2020/*; grep -n "exp2-roi-noise-equal\|proposed\|verifications\|round:" -r entries/volfart-2020/entry.yaml; grep -n "^[a-z_]*:" entries/volfart-2020/entry.yaml
```

```
# Volfart et al. (2020) from Dryad m8t391m

Tests the findings of [Volfart, Jonas, Maillard, Colnat-Coulbois and Rossion (2020)](https://doi.org/10.1371/journal.pbio.3000659)
on [DRYAD:m8t391m](https://doi.org/10.5061/dryad.m8t391m) (version 55448), which holds averaged scalp EEG of 12 and 20
participants and intracerebral EEG (SEEG) of seven patients watching sequences of faces and names in which the identity changes at 0.571 Hz.

| Claims | Outcome |
|---|---|
| Experiment 1, scalp and ROI responses, topography, noise, individual significance, base rate (9) | Reproduced (3 rest on an assumption) |
| Experiment 1, fixation-cross task and face recognition | Partially reproduced (rests on an assumption; the questionnaire is not deposited) |
| Experiment 2a, significant harmonics over the scalp, overall and by condition (2) | Partially reproduced (1 rests on an assumption) |
| Experiment 2a, condition and hemisphere effects, Face Name against the sum of the controls, base rate (17) | Reproduced (4 rest on an assumption) |
| Experiment 2a, noise level of the left and right ROIs | Partially reproduced (rests on an assumption; a change to not reproduced is proposed) |
| Experiment 2a, fixation-cross task by condition | Blocked: metadata insufficient |
| Experiment 2b, SEEG (8) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The SEEG files of patients P1, P2, P4 and P5 hold no signal, and those of P6 hold 14.9 s of each 59.5 s
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/volfart-2020/reproduce_volfart_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i in(0,29,51,52,53) or i>=64 or 'noise' in s and c['cell_type']=='markdown' or 'partial' in s.lower():
        print('=====',i,c['cell_type'],c.get('id'));print(s)
        for o in c.get('outputs',[]): print('--out--',''.join(o.get('text',o.get('data',{}).get('text/plain','')))[:5000])
E
```

```
===== 0 markdown c000
# Reproducing Volfart et al. (2020) from Dryad m8t391m

**Paper.** Volfart A, Jonas J, Maillard L, Colnat-Coulbois S, Rossion B (2020). Neurophysiological evidence for
crossmodal (face-name) person-identity representation in the human left ventral temporal cortex. *PLoS Biology*.
[doi:10.1371/journal.pbio.3000659](https://doi.org/10.1371/journal.pbio.3000659). The claims file was written from
the version of record (JATS XML from PubMed Central, with the legends of S1 to S9 Fig).

**Dataset.** [DRYAD:m8t391m](https://doi.org/10.5061/dryad.m8t391m), version 55448. The paper cites the DOI without a
version, and this is the only version Dryad lists. Files read, with the MD5 the file list gives:
`FaceNameAssociation_Metadata.zip` (2290c92cb29a0120b56687dbf0d77dbe) and
`README_for_FaceNameAssociation_Metadata.txt` (e180fbc990bd3519839a49f451672525). They are read in place from the
staged copy, as Dryad needs a token (docs/archives/dryad.md).

**What the dataset holds.** One averaged, preprocessed scalp epoch per participant (Experiment 1) or per participant
and condition (Experiment 2a), and SEEG epochs by patient and condition (Experiment 2b). The SEEG signals of four of
the seven patients are empty and those of a fifth are cut to a quarter of their length (shown below).

**Readings.** The claims file names details the paper leaves open. Each section runs them: Ba and Bb (baseline bins 2
to 11, or 2 to 12, on each side, without the maximum and minimum), Za and Zb (Z-score bins 1 to 11, or 2 to 12), S
[... 286 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ea3def0-6abf-4f82-8c39-cc9416351984/tool-results/bqn16qk76.txt",
 "offset": 150
}
```

```
150	     4). Whether the dataset holds those data is the author's to find.
151	   - `depends_on`: the claims whose result this one uses, such as the cells
152	     another claim selects.
153	   - `datasets`: only when the paper is tested on more than one dataset (its
154	     `papers/datasets/<paper>.yaml` lists several): the folder names of the
155	     ones the claim rests on. With one dataset, leave it out; every claim
156	     rests on it. A claim on data in none of them is `data: elsewhere`, or
157	     rests on a dataset listed as not available.
158	   - A paper that reuses its datasets (`relation: reuses` in
159	     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
160	     its own findings, from its analysis of those data. Its findings on
161	     recordings of its own, or on other data, are `data: elsewhere` when they
162	     are public and blocked as `data_missing` when not; the claims the
163	     reused dataset can test are the ones the attempt is about.
164	
165	### 4. Data from outside the paper's own recordings
166	
167	Say, for each claim, what data the paper's test uses (`data`, above). When the
168	paper relies on outside data (a model, a reference dataset, measurements of
169	the same cells made by another method), or deposited part of its data in
[... 651 more lines not kept]
```

**Agent calls Bash**

```bash
F=attempts/volfart-2020-01.yaml; wc $F; cat $F | head -c 28000
```

```
1214 10179 68425 attempts/volfart-2020-01.yaml
schema_version: 3
id: volfart-2020-01
datasets:
- archive: dryad
  id: m8t391m
  version: '55448'
  doi: 10.5061/dryad.m8t391m
  relation: primary
paper: doi:10.1371/journal.pbio.3000659
date: '2026-12-26'
entry: volfart-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/volfart-2020-01.yaml
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1ea3def0-6abf-4f82-8c39-cc9416351984/tool-results/bobo7dmhv.txt

Preview (first 2KB):
e can be tested. In P6 the 14.9 s
    hold 8 whole identity cycles, so harmonics are 8 bins apart and the paper's 22 surrounding bins run
    into the neighbouring harmonics. The paper reports no ATL response in P3 and P7. In P7 no contact
    of the P', TB' or TM' electrodes passes Z > 3.1. In P3 the contacts P'2 to P'5 and C'14 pass in Face
    Name, and the dataset does not say whether the paper counted them as ventral ATL. The paper calls
    the temporal pole "anterior to the ATL in our study" (Discussion) and does not list it among the ventral
    ATL regions (Methods), which would exclude P'2 to P'5 if P' is a temporal pole electrode, an inference
    made here from its coordinates (y = 18). C'14 (-64, -20, -13) stays open. It is 8.7 mm from TM'11
    of P5, which the paper counts as ATL. The ATL membership of the 196 contacts is also not given (metadata_insufficient).
    The criterion would call significant contacts in one patient a partial reproduction; it is not applied
    because the patients the claim rests on are absent.
- claim: seeg-atl-condition-profiles
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_volfart_2020.ipynb
  output: finding-seeg-empty
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/volfart-2020/author-revise-2-report.md; python - <<'E'
import json
nb=json.load(open('entries/volfart-2020/reproduce_volfart_2020.ipynb'))
for i in(29,52): 
  for o in nb['cells'][i]['outputs']: print(''.join(o.get('text','')))
E
grep -n "exp2-roi-noise-equal" -A30 claims/*volfart* | head -60; ls attempts | head -50; grep -rn "verification" tools/*.py | head -20
```

```
**Round 2 revision of `volfart-2020-01`**

The entry passes its checks with 0 errors, and the notebook re-ran cleanly in 64 s. All previously printed results are unchanged; the new run only adds output.

**Outcomes**
- **No outcome changed.** The counts are still 26 reproduced, 4 partially reproduced and 9 blocked. The verifier agreed with all 39.
- **One change is proposed, so round 3 is needed.** For `exp2-roi-noise-equal` I propose `not_reproduced` in place of `partially_reproduced`.
  - The criterion needs no left-right noise difference in all three conditions. Under the adopted reading, all four versions find one in Face Only and Name Only.
  - The verifier said this is "not reproduced" if applied strictly, but kept "partial" as a judgement.
  - The verifier did not have the protocol, which says a claim of absence is not reproduced when the test finds the effect.
  - The notebook now also prints the size of the difference under every reading.

**Corrected or added**
- **Whole-scalp Z-scores:** "Most are higher" is replaced by counts. Of 29 values, 14 or 13 are above the printed level, depending on the bins used, and one is below. The notes now say this limits confidence in the two partial outcomes that rest on these scores.
- **Noise assumption:** the S1 Fig legend is now quoted separately for each experiment. For the Experiment 2 scalp data it does not support the adopted reading, which is carried over from Experiment 1.
- **SEEG notes:** P'2 to P'5 of P3 meet the paper's definition of a "pure" response. The notes now say so and give the passages that would exclude them. That P' is a temporal pole electrode is labelled as my inference from coordinates.
- **Exchanged coordinates (finding 7):** both contacts lie within 0.6 mm of their electrode's line in the files, and the printed positions are 26 to 27 mm off. The exchange is therefore more likely in the paper, though a swap of whole electrodes between the two patients' files is not excluded.
- **Missing output
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
F=attempts/volfart-2020-01.yaml; ls -la executed/volfart-2020 2>&1; git status --short | head; grep -n "^[a-z_]*:\|^- by\|^  round\|  kind:\|roi-noise-equal\|reviewed" $F | tail -60; L=$(grep -n "^verifications:" $F | cut -d: -f1); sed -n "$L,$((L+45))p" $F; grep -n "exp2-roi-noise-equal" -A16 $F | tail -45; tail -30 $F
```

```
total 160
drwxr-xr-x 3 runner runner   4096 Dec 26 06:03 .
drwxr-xr-x 3 runner runner   4096 Dec 26 06:37 ..
-rw-r--r-- 1 runner runner    317 Dec 26 06:03 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 06:02 .venv
-rw-r--r-- 1 runner runner 143269 Dec 26 06:03 reproduce_volfart_2020.ipynb
-rw-r--r-- 1 runner runner    171 Dec 26 06:03 result.json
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
1:schema_version: 3
2:id: volfart-2020-01
3:datasets:
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/*/verifier-3-report.md | head; ls transcripts/*/author-revise-3* | head; python - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml')):
    v=yaml.load(open(f),Loader=yaml.CSafeLoader).get('verifications') or []
    if len(v)==3 and n<3:
        n+=1; x=dict(v[2]); x['results']=x['results'][:2]; print(f); print(yaml.safe_dump(x,sort_keys=False,width=110,allow_unicode=True))
E
sed -n 215,245p tools/build_site.py; cat transcripts/volfart-2020/verifier-3.md | head -40; grep -n "proposed" tools/entry.py
```

```
transcripts/aimon-2019/verifier-3-report.md
transcripts/alonso-2020/verifier-3-report.md
transcripts/andrews-2024/verifier-3-report.md
transcripts/asari-2009/verifier-3-report.md
transcripts/baker-2024/verifier-3-report.md
transcripts/bech-2026/verifier-3-report.md
transcripts/beinlich-2024/verifier-3-report.md
transcripts/belal-2026/verifier-3-report.md
transcripts/bennett-2024/verifier-3-report.md
transcripts/brudner-2026/verifier-3-report.md
transcripts/aimon-2019/author-revise-3-report.md
transcripts/aimon-2019/author-revise-3.md
transcripts/alonso-2020/author-revise-3-report.md
transcripts/alonso-2020/author-revise-3.md
transcripts/andrews-2024/author-revise-3-report.md
transcripts/andrews-2024/author-revise-3.md
transcripts/asari-2009/author-revise-3-report.md
transcripts/asari-2009/author-revise-3.md
transcripts/baker-2024/author-revise-3-report.md
transcripts/baker-2024/author-revise-3.md
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 640,685p attempts/volfart-2020-01.yaml; grep -rn "partial\|two partial" attempts/volfart-2020-01.yaml | sed -n 1,40p; python - <<'E'
import json
nb=json.load(open('executed/volfart-2020/reproduce_volfart_2020.ipynb'))
for i in(29,30,52): 
  c=nb['cells'][i]
  if c['cell_type']=='markdown': print(''.join(c['source']))
  for o in c.get('outputs',[]): print(''.join(o.get('text','')))
E
python tools/entry.py --help | head -30; git check-ignore executed; head -c 300 entries/volfart-2020/reproduce_volfart_2020.ipynb; tail -c 300 entries/volfart-2020/reproduce_volfart_2020.ipynb; grep -rln "volfart-2020" --include=* . --exclude-dir=.git --exclude-dir=.venv 2>/dev/null | head -20
```

```
output: claim:exp2-roi-face-name-larger
- kind: paper_inconsistency
  statement: The Methods say that Wilcoxon signed-rank tests were Bonferroni adjusted, but the p-values
    printed for the three conditions over all electrodes (0.003, 0.002 and 0.39) match the unadjusted
    ones found here (0.0028, 0.0019 and 0.3905). Adjusted, they are 0.0085, 0.0058 and 1. No conclusion
    changes.
  notebook: reproduce_volfart_2020.ipynb
  output: claim:exp2-scalp-face-name-larger
- kind: methods_unavailable
  statement: Question for the paper's authors. Is the amplitude spectrum in microvolts normalised and
    doubled (half spectrum)? The paper does not say. Four claims rest on assuming that it is; undoubled,
    every mean amplitude is half the printed one.
  notebook: reproduce_volfart_2020.ipynb
  output: claim:exp1-roi-middle-lower
- kind: methods_unavailable
  statement: Question for the paper's authors. Do the 22 bins of the scalp Z-score leave out the bin next
    to the bin of interest? The scalp Methods say 11 bins on either side and the SEEG Methods exclude
    it. Two claims rest on assuming that it is left out.
  notebook: reproduce_volfart_2020.ipynb
  output: claim:exp1-individual-significance
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B3 -A8 "absence" docs/protocol.md; python - <<'E'
import json
s=open('entries/volfart-2020/reproduce_volfart_2020.ipynb').read()
print(json.dumps(json.loads(s),indent=1,ensure_ascii=False)==s.rstrip('\n'), s.endswith('\n'), json.dumps(json.loads(s),indent=1)==s.rstrip('\n'))
E
sed -n 280,322p attempts/volfart-2020-01.yaml; date -u
```

```
134-     the claim as `methods_underspecified` when no choice is defensible
135-     (author, step 1.6), with every result shown. An outcome that rests on a
136-     choice the paper does not make is marked as resting on an assumption.
137:   - For a claim of absence ("no difference", "did not change"), the
138-     criterion names the test and threshold the paper used. The claim is
139-     reproduced when that test does not find the effect and not reproduced
140-     when it does; give the size of the effect either way. The rule for
141:     several readings does not apply: absence is judged on the paper's test
142-     alone, as written, even when the test mixes in a condition that does
143-     not belong (show the cleaner test as a variant).
144-   - If a criterion turns out unable to decide (two candidates tied), break
145-     the tie as the paper's methods or code imply, record it as a deviation,
146-     and show the other result.
147-   - `data`: what the paper's test of the finding uses, from the paper:
148-     `dataset` (the default: the data the paper describes recording),
149-     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
True True True
- claim: exp2-roi-noise-equal
  outcome: partially_reproduced
  notebook: reproduce_volfart_2020.ipynb
[... 41 more lines not kept]
```

**Agent**

The rule is in the protocol (`docs/protocol.md:137`), so the proposal cites it correctly. Next I'm applying the change and the verifier's four text corrections, then re-running the entry.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json, textwrap, yaml, re
def wrap(s, ind): return textwrap.fill(" ".join(s.split()), 104, initial_indent="", subsequent_indent=" "*ind, break_long_words=False, break_on_hyphens=False)
P='attempts/volfart-2020-01.yaml'; t=open(P).read(); old=yaml.safe_load(t)
def one(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:60]); return s.replace(a,b)
i=t.index('- claim: exp2-roi-noise-equal\n'); j=t.index('- claim: exp2-sum-not-lateralized\n')
b=t[i:j]
b=one(b,'  outcome: partially_reproduced\n','  outcome: not_reproduced\n')
b=b[:b.index('  proposed:\n')]
notes="""The criterion asks for p of at least 0.05 in all three conditions and defines no partial outcome. Around 0.571 Hz
alone, the reading adopted, all four versions find a difference in Face Only (p = 0.006 to 0.043) and Name Only (0.009 to 0.043),
and none in Face Name (0.190 to 0.346). The noise is higher on the right by 10 to 16% in Face Only, 10 to 20% in Name Only and 9 to
12% in Face Name. The outcome depends on that reading. In the chunk summed over six harmonics, three of four versions find no difference
in any condition (smallest p = 0.063) and the fourth finds one in Name Only (0.046), so under that reading the claim would be
reproduced in three versions. No reading gives both ends of the printed range, 0.30 to 0.98. The summed chunk comes closer to
it. In the grand average its three p-values are 0.406 to 0.478 with bins 1 to 11, all inside the range, and 0.181 to 0.971 with
bins 2 to 12. The reading was changed from the summed chunk to 0.571 Hz alone after verification round 1, when the results of both were
known. Question for the authors, was the noise taken on the summed harmonics or around 0.571 Hz, in the grand
average or per participant, and with which test?"""
b=b[:b.index('  notes: ')]+'  notes: '+wrap(notes,4)+'\n'+b[b.index('  deviations:\n'):]
k=b.index("  - 'Assumption: "); l=b.index('  - The test is a one-way')
dev="""Assumption: the noise is the SD of the bins around 0.571 Hz alone. The reason is the paper's wording, "the bins surrounding the
identity-oddball frequency, i.e., 22 bins" (Results, Experiment 1). The S1 Fig legend says "around the identity-oddball frequency" for
Experiment 1 and "around the identity-oddball bin" for the SEEG, but only "the mean standard deviation of the noise" for the scalp
data of Experiment 2, so the reading is carried over from Experiment 1. The F printed for Experiment 1 (0.935) is weak support. One
version at 0.571 Hz comes nearest to it (0.912, participant means with bins 1 to 11), but the other three give 0.535, 0.842 and 1.660, and
with bins 2 to 12, used for two Z-score claims, the participant means give 0.535. The summed chunk has support too, as the paper offers the
noise check for the summed response and the p-values of that reading come closer to the printed range in Experiment 2a. Both sets of bins
and both orders of averaging were run and give the same outcome under the reading adopted."""
b=b[:k]+"  - '"+wrap(dev.replace("'","''"),4)+"'\n"+b[l:]
t=t[:i]+b+t[j:]
rev="""Round 3. The one proposed change of outcome, exp2-roi-noise-equal from partially_reproduced to not_reproduced, and the analysis
behind it (cells 1, 29, 52 and 53 of the executed notebook), with the claims file, the paper and the attempt record. Nothing else was reviewed.
The verifier worked from the code and the printed outputs and did not download the data or re-run the notebook. It found no misreading of the
paper in the claims file for this claim. It did not have docs/protocol.md, so it could not confirm the rule the proposal cited, and its agreement
rests on the criterion alone. Its report is transcripts/volfart-2020/verifier-3-report.md."""
reason="""Yes, resting on the assumed noise reading. The criterion needs p of at least 0.05 in all three conditions under test (a). With
noise around 0.571 Hz alone, all four versions fail in Face Only (p = 0.006 to 0.043) and Name Only (p = 0.009 to 0.043) (cell 52). The
criterion defines no partial outcome, so "partially reproduced" had no basis in the criterion. I used that label in rounds 1 and 2
as my own judgement, and I withdraw it. The failure is not only a matter of testing three conditions. Multiplying the smallest p of each
version by three still gives 0.018 to about 0.04. The choice of reading was not made to reach the result, but it was made after the
results were known. It follows the paper's wording for Experiment 1 and moves the outcome away from agreement with the paper. The outcome
depends on that reading. With the chunk summed over six harmonics, three of four versions would give "reproduced".
Corrections to the text. (1) Evidence for the other reading is understated. In the grand average with bins 1 to 11, all three p-values
of the summed chunk (0.406 to 0.478) lie inside the printed range. (2) The Experiment 1 comparison is weak support. The nearest F, 0.912
against the printed 0.935, comes from one version only, and the wording of the paper is the better reason for the choice and should carry it.
(3) Cell 53 misstates my reason for the partial label. I called it a judgement and did not give that reason. (4) Cell 53, the summary
table in cell 66, the README row and the record notes still give "partially reproduced" with a change proposed."""
resp="""Outcome set to not_reproduced and the proposal removed; the claim stays marked as resting on an assumption. (1) The notes and
cell 53 now give the p-values of the summed chunk in the grand average and say that they come closer to the printed range. (2) The paper's
wording now carries the assumption, and the F of all four versions at 0.571 Hz is given, with the comparison called weak. (3) The sentence
on the verifier's reason is removed from cell 53. (4) Cell 53, the summary, the README and the notes give the new outcome. The notes and cell 53
also say that the reading was changed after its results were known. The rule the proposal cited is in docs/protocol.md, under Reader, on
claims of absence. No analysis was changed."""
t=t.rstrip('\n')+f"""
- date: '2026-12-26'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: {wrap(rev,4)}
  results:
  - claim: exp2-roi-noise-equal
    agrees: true
    outcome: not_reproduced
    reason: {wrap(reason,6)}
    response: {wrap(resp,6)}
"""
new=yaml.safe_load(t)
for a,c in zip(old['outcomes'],new['outcomes']):
    if a!=c: print('changed outcome', a['claim'], [x for x in set(a)|set(c) if a.get(x)!=c.get(x)])
assert old['verifications']==new['verifications'][:2] and all(old[x]==new[x] for x in old if x not in('outcomes','verifications'))
open(P,'w').write(t)

N='entries/volfart-2020/reproduce_volfart_2020.ipynb'; nb=json.load(open(N))
def setsrc(c,s): c['source']=s.splitlines(True)
c=nb['cells'][53]; s=''.join(c['source']); k=s.index('### Face Name against the sum')
setsrc(c,'''**Result: not reproduced, resting on how the noise is measured.** The criterion asks for p of at least 0.05 in all three conditions and defines no
partial outcome. Around 0.571 Hz alone, the reading adopted, all four versions find a difference in Face Only (p = 0.006 to 0.043) and Name Only
(p = 0.009 to 0.043), and none in Face Name (p = 0.19 to 0.35). The noise is higher on the right by 10 to 16% in Face Only, 10 to 20% in Name Only and
9 to 12% in Face Name.

**The outcome depends on that reading.** In the chunk summed over six harmonics three of four versions find no difference in any condition (smallest
p = 0.063) and the fourth finds one in Name Only (p = 0.046), so under that reading the claim would be reproduced in three of four versions.

The assumption is the noise around 0.571 Hz alone, and the reason is the paper's wording, "the bins surrounding the identity-oddball frequency" (Results,
Experiment 1, "i.e., 22 bins"). The S1 Fig legend says "around the identity-oddball frequency" for Experiment 1 and "around the identity-oddball bin" for the SEEG, but for the scalp data of
Experiment 2 only "the mean standard deviation of the noise", so the reading is carried over from Experiment 1. It gives the same outcome with both sets of bins and both orders of averaging.
The reading was changed from the summed chunk to 0.571 Hz alone after the first verification round, when the results of both were known.

The printed values do not settle the choice:

- The F printed for Experiment 1 is 0.935. One version at 0.571 Hz comes nearest to it (0.912, participant means with Za), but the other three give 0.535, 0.842 and 1.660, and with Zb, the bins
  assumed for two Z-score claims, the participant means give 0.535. This is weak support.
- The p-values printed for Experiment 2a are 0.30 to 0.98. No reading gives both ends. The summed chunk comes closer. In the grand average its three p-values are 0.406 to 0.478 with Za, all inside the
  range, and 0.181 to 0.971 with Zb. The paper also offers the noise check for the summed response.

The baseline-corrected variant finds no difference, but it is not a reading of the claims file and does not decide.

'''+s[k:])
c=nb['cells'][66]; s=''.join(c['source'])
setsrc(c,one(s,'partially reproduced (assumption: noise measure); change to not reproduced proposed','not reproduced (assumption: noise measure)'))
open(N,'w').write(json.dumps(nb,indent=1)+'\n')
R='entries/volfart-2020/README.md'; r=open(R).read()
r=one(r,'Partially reproduced (rests on an assumption; a change to not reproduced is proposed)','Not reproduced (rests on an assumption; under the other reading of the noise measure, three of four versions would reproduce it)')
open(R,'w').write(r)
E
python $TMPDIR/edit.py && git diff --stat && time python tools/entry.py all entries/volfart-2020 2>&1 | tail -30
```

```
changed outcome exp2-roi-noise-equal ['proposed', 'deviations', 'notes', 'outcome']
 attempts/volfart-2020-01.yaml                     | 93 +++++++++++++++--------
 entries/volfart-2020/README.md                    |  2 +-
 entries/volfart-2020/reproduce_volfart_2020.ipynb | 29 ++++---
 3 files changed, 81 insertions(+), 43 deletions(-)
Installed kernelspec registry-volfart-2020 in executed/volfart-2020/.venv/share/jupyter/kernels/registry-volfart-2020
0 error(s)
pass  reproduce_volfart_2020.ipynb  (54 s)

real	1m4.432s
user	2m46.822s
sys	0m5.029s
```

**Agent**

The entry passes with 0 errors. Now checking that the re-run printed the same numbers, and that the text follows the prose rules.

**Agent calls Bash**

```bash
python - <<'E'
import json,yaml,collections
nb=json.load(open('executed/volfart-2020/reproduce_volfart_2020.ipynb'))
print(''.join(''.join(o.get('text','')) for o in nb['cells'][52]['outputs'])[:3200])
print(sum(o['output_type']=='error' for c in nb['cells'] for o in c.get('outputs',[])),'errors')
src=json.load(open('entries/volfart-2020/reproduce_volfart_2020.ipynb'))
print([''.join(a['source'])==''.join(b['source']) for a,b in zip(src['cells'],nb['cells'])].count(False),'source mismatches')
a=yaml.safe_load(open('attempts/volfart-2020-01.yaml'))
print(collections.Counter(o['outcome'] for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if 'proposed' in o],len(a['verifications']))
E
git diff | grep '^+' | grep -n -i '—\|\brather\b'; git diff entries/volfart-2020/reproduce_volfart_2020.ipynb | grep '^[-+]' | grep -v '"' ; git status --short | grep -v '^??'; date -u
```

```
('sum', 'Za', 'participants')        (a) one-way ANOVA p by condition [0.1   0.177 0.046] difference; (b) paired p [0.059 0.029 0.011]
('sum', 'Za', 'grand')               (a) one-way ANOVA p by condition [0.453 0.478 0.406] no difference; (b) paired p [0.538 0.377 0.276]
('sum', 'Zb', 'participants')        (a) one-way ANOVA p by condition [0.102 0.308 0.063] no difference; (b) paired p [0.06  0.073 0.008]
('sum', 'Zb', 'grand')               (a) one-way ANOVA p by condition [0.553 0.971 0.181] no difference; (b) paired p [0.629 0.972 0.134]
('0.571 Hz', 'Za', 'participants')   (a) one-way ANOVA p by condition [0.19  0.043 0.009] difference; (b) paired p [0.08  0.    0.021]
('0.571 Hz', 'Za', 'grand')          (a) one-way ANOVA p by condition [0.227 0.006 0.043] difference; (b) paired p [0.246 0.016 0.081]
('0.571 Hz', 'Zb', 'participants')   (a) one-way ANOVA p by condition [0.206 0.043 0.013] difference; (b) paired p [0.079 0.002 0.016]
('0.571 Hz', 'Zb', 'grand')          (a) one-way ANOVA p by condition [0.346 0.014 0.04 ] difference; (b) paired p [0.41  0.062 0.046]

Left and right ROI means (x2, uV), and conditions with p < 0.05 under (a):
('sum', 'Za', 'participants')        {'FaceName': '0.2934, 0.3226 (+10%)', 'FaceOnly': '0.3055, 0.3211 (+5%)', 'NameOnly': '0.3087, 0.3319 (+7%)'} ; difference in ['NameOnly']
('sum', 'Za', 'grand')               {'FaceName': '0.1081, 0.1155 (+7%)', 'FaceOnly': '0.1075, 0.1108 (+3%)', 'NameOnly': '0.1154, 0.1220 (+6%)'} ; difference in []
('sum', 'Zb', 'participants')        {'FaceName': '0.2967, 0.3297 (+11%)', 'FaceOnly': '0.3182, 0.3300 (+4%)', 'NameOnly': '0.3169, 0.3395 (+7%)'} ; difference in []
('sum', 'Zb', 'grand')               {'FaceName': '0.1194, 0.1266 (+6%)', 'FaceOnly': '0.1197, 0.1200 (+0%)', 'NameOnly': '0.1259, 0.1359 (+8%)'} ; difference in []
('0.571 Hz', 'Za', 'participants')   {'FaceName': '0.1954, 0.2140 (+10%)', 'FaceOnly': '0.1908, 0.2139 (+12%)', 'NameOnly': '0.2038, 0.2263 (+11%)'} ; difference i
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/volfart-2020/reproduce_volfart_2020.ipynb'))
print(''.join(''.join(o.get('text','')) for o in nb['cells'][29]['outputs']))
E
git diff attempts/volfart-2020-01.yaml | grep '^+' | tail -62
```

```
('sum', 'Za', 'participants'): F(2,6) = 3.487, p = 0.099; ROI means x2 (LOT, MID, ROT) [0.25  0.235 0.259] uV
('sum', 'Za', 'grand'): F(2,6) = 0.570, p = 0.593; ROI means x2 (LOT, MID, ROT) [0.098 0.092 0.095] uV
('sum', 'Zb', 'participants'): F(2,6) = 4.668, p = 0.060; ROI means x2 (LOT, MID, ROT) [0.25  0.231 0.259] uV
('sum', 'Zb', 'grand'): F(2,6) = 1.066, p = 0.402; ROI means x2 (LOT, MID, ROT) [0.101 0.091 0.094] uV
('0.571 Hz', 'Za', 'participants'): F(2,6) = 0.912, p = 0.451; ROI means x2 (LOT, MID, ROT) [0.148 0.141 0.156] uV
('0.571 Hz', 'Za', 'grand'): F(2,6) = 1.660, p = 0.267; ROI means x2 (LOT, MID, ROT) [0.053 0.05  0.061] uV
('0.571 Hz', 'Zb', 'participants'): F(2,6) = 0.535, p = 0.611; ROI means x2 (LOT, MID, ROT) [0.149 0.144 0.154] uV
('0.571 Hz', 'Zb', 'grand'): F(2,6) = 0.842, p = 0.476; ROI means x2 (LOT, MID, ROT) [0.055 0.053 0.061] uV

+  notes: The criterion asks for p of at least 0.05 in all three conditions and defines no partial outcome. Around
+    0.571 Hz alone, the reading adopted, all four versions find a difference in Face Only (p = 0.006 to
+    0.043) and Name Only (0.009 to 0.043), and none in Face Name (0.190 to 0.346). The noise is higher
+    on the right by 10 to 16% in Face Only, 10 to 20% in Name Only and 9 to 12% in Face Name. The
+    outcome depends on that reading. In the chunk summed over six harmonics, three of four versions find
+    no difference in any condition (smallest p = 0.063) and the fourth finds one in Name Only (0.046),
+    so under that reading the claim would be reproduced in three versions. No reading gives both ends of
+    the printed range, 0.30 to 0.98. The summed chunk comes closer to it. In the grand average its three
+    p-values are 0.406 to 0.478 with bins 1 to 11, all inside the range, and 0.181 to 0.971 with bins 2
+    to 12. The reading was changed from the summed chunk to 0.571 Hz alone after verification round 1,
+    when the results of both were known. Question for the authors, was t
[... 51 more lines not kept]
```

**Agent**

**Round 3 revision of `volfart-2020-01`**

The verifier agreed with the one proposed change, so one outcome changed and no proposals stand. The entry passes its checks with 0 errors. The notebook re-ran cleanly in 54 s, and the noise results behind the change are the same as before.

**Outcome changed**
- `exp2-roi-noise-equal` goes from `partially_reproduced` to `not_reproduced`, and is still marked as resting on an assumption.
- The criterion needs no left-right noise difference in all three conditions. With noise measured around 0.571 Hz alone, all four versions find one in Face Only and Name Only.
- The outcome depends on that reading. With the noise summed over six harmonics, three of four versions would reproduce the claim.

The counts are now 26 reproduced, 3 partially reproduced, 1 not reproduced and 9 blocked.

**Text corrected, as the verifier asked**
- **Support for the other reading:** the notes and notebook now say that the summed noise comes closer to the paper's printed p-values in Experiment 2a.
- **Basis for the assumption:** it now rests on the paper's wording. The match to the F printed for Experiment 1 is described as weak support, with all four values given.
- **Verifier's reason:** the notebook no longer misstates why the verifier accepted the partial label.
- **Timing of the choice:** the notes and notebook now say that the reading was changed after round 1, when both sets of results were known.
- **New outcome:** the notebook summary, entry README and attempt notes all give it.

**Round 3 record**
- Round 3 is recorded under `verifications` with one result, for this claim.
- The verifier did not have the protocol and could not confirm the rule the proposal cited. I checked it: `docs/protocol.md` says a claim of absence is not reproduced when the test finds the effect.

How the authors measured the noise in Experiment 2a remains a question for them, and their answer could change this outcome. Nothing was committed or pushed.

## End of run

17 turns, 2 minutes, $0.94 at API prices, result: success.
