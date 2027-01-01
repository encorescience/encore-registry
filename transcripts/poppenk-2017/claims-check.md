# poppenk-2017 · claims-check · run 52890012000

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt claims/poppenk-2017.yaml; grep -n "Reader" docs/protocol.md; python tools/claims_check.py claims/poppenk-2017.yaml paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/poppenk-2017.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Poppenk & Norman (2017), Journal of Cognitive Neuroscience, "Multiple-object
2	# Tracking as a Tool for Parametrically Modulating Memory Reactivation",
3	# doi:10.1162/jocn_a_01132, on OpenNeuro dataset ds002311.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the full text as served by PubMed Central (PMC5502712, JATS XML flattened to text),
8	# in paper/10.1162-jocn_a_01132.txt, with Methods, Results, figure legends and Table 1. No PDF was
9	# supplied, so no figure image was read and no value is taken from a figure. The text cites no
10	# supplement. The figure numbers of the legends are not printed in the extracted text; they are
11	# assigned here from the citations in the Results.
12	#
13	# Code: the paper links no analysis code of its own, only the Princeton MVPA Toolbox
14	# (http://www.pni.princeton.edu/mvpa/). Read from github.com/PrincetonUniversity/
15	# princeton-mvpa-toolbox at commit 214b50db425aa5bbe3aeaa49bc088c9334787d0c (train_ridge.m,
16	# test_ridge.m, cross_validation.m, perfmet_maxclass.m, zscore_runs.m). It is a general library:
17	# it fixes how a ridge classifier is fitted and scored by default, not which options were used.
18	# The Methods also say the classifier was run "in the same manner as described in" Poppenk &
19	# Norman (2014), a separate paper that was not supplied and was not read.
20	#
[... 914 more lines not kept]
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
ls -la paper; sed -n 1,130p paper/10.1162-jocn_a_01132.txt
```

**Agent calls Bash**

```bash
sed -n 131,308p paper/10.1162-jocn_a_01132.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); grep -n -A25 "^checks:" $f; grep -n -i "check" tools/claims_check.py | head -30
```

```
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
909:checks:
910-- date: 2026-12-27
911-  kind: agent
912-  model: "claude-opus-5-6"
913-  ready: true
914-  changes:
915-  - Read against the full text and the figure images on the publisher's site (version 3). The six
916-    p-values the checker does not find were in the file before and are in the text as powers of ten.
917-  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
918-    events of their own are open in the Methods and were not named; added, with readings.
919-  - fig1c-voltage-tracks-lfp, Pearson at zero lag was not marked as a choice; the paper names no
920-    coefficient.
921-  - fig1s2-emg-pupil, the 50 ms limit on zero lag was the only reading and is not in the paper; the panel
922-    spans 100 s, so 1 s is added as a reading. The maximum must be positive, as drawn, in place of
923-    the largest absolute value.
924-  - fig2s5-unrestrained-lfp, the criterion put M2 in the somatomotor subnetwork, but Figure 2C i does not,
925-    and the legend counts four regions of the five plotted; both sets are now readings.
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-jocn_a_01132.txt",
 "offset": 10,
 "limit": 75
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-jocn_a_01132.txt",
 "offset": 85,
 "limit": 110
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 195,215p paper/10.1162-jocn_a_01132.txt; echo ======; grep -n -i "table\|acknowl\|supplement\|github\|http" paper/10.1162-jocn_a_01132.txt | cut -c1-200 | tail -15; tail -45 paper/10.1162-jocn_a_01132.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | sed -n 1,108p; ls papers/datasets/poppenk-2017.yaml && cat papers/datasets/poppenk-2017.yaml; python -c "
import json;print(json.dumps(json.load(open('schemas/claims.schema.json'))['properties'],indent=0)[:6000])"; mkdir -p $TMPDIR/tb; cd $TMPDIR/tb; for d in core/learn/train_ridge.m core/learn/test_ridge.m core/learn/cross_validation.m; do curl -sS -m 20 -o $(basename $d) -w "%{http_code} $d\n" https://raw.githubusercontent.com/PrincetonUniversity/princeton-mvpa-toolbox/214b50db425aa5bbe3aeaa49bc088c9334787d0c/$d; done; cat train_ridge.m
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/tb; grep -n -i "perfmet\|defaults" cross_validation.m | head -20; grep -v "^%" test_ridge.m | head -60; for p in core/learn/perfmet_maxclass.m core/preproc/zscore_runs.m; do curl -sS -m 20 -w "%{http_code} $p\n" -o $(basename $p) https://raw.githubusercontent.com/PrincetonUniversity/princeton-mvpa-toolbox/214b50db425aa5bbe3aeaa49bc088c9334787d0c/$p; done; cd - >/dev/null
sed -n 205,268p paper/10.1162-jocn_a_01132.txt | grep -v '^$'
grep -n -i "rather\|—" claims/poppenk-2017.yaml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/poppenk-2017.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r('''#   (visualization rated 1 to 4, then 4AFC; an item is dropped once chosen correctly).
''','''#   (visualization rated 1 to 4, then 4AFC; an item is dropped once chosen correctly). Table 1 also
#   lists, for Day 3 in the testing room, the same set in a "Study block (Fig. 1A) without initial
#   pairing", that is, a further round of the block without the first viewing of the pairs.
''')
r('''# - The Phase 5 timecourse starts''','''# - Table 1 gives the recall manipulation set a second study block on Day 3, in the testing room. The
#   Methods text does not mention it, and says the entire third session was inside the scanner.
# - The Phase 5 timecourse starts''')
r('''    item stays in the list until it gets a correct multiple-choice response (Methods, Phase 1,
    paragraph 3). Reproduced when both values are within tolerance.
''','''    item stays in the list until it gets a correct multiple-choice response (Methods, Phase 1,
    paragraph 3). The test meant is the one that follows the initial study of the 30 pairs, which
    the sentence describes (Table 1, Day 2). Table 1 lists a further block with the same set on Day
    3, without initial pairing; its trials are not counted, and its count is shown apart if the data
    hold it. Reproduced when both values are within tolerance.
''')
r('''participants. The recall manipulation set was tested in Phase 2 and the localizer set in the
    scanner before Phase 3. Open in the paper, which passes through the list count, either (a) every
    test trial, or (b) for each item the trial with the correct choice, as the scores are described
    as sampled "immediately before correctly identifying the visualized scene in 4AFC". Reproduced
    when, under one reading, both values are within tolerance; partially reproduced when only one
    is; not reproduced otherwise.
''','''participants. The recall manipulation set was tested in Phase 2 and the localizer set in the
    scanner, during the anatomical scan that came before the localizer task (Methods, Phase 3,
    paragraph 1; Table 1). Open in the paper, (1) which passes through the list count, either (a)
    every test trial, or (b) for each item the trial with the correct choice, as the scores are
    described as sampled "immediately before correctly identifying the visualized scene in 4AFC";
    (2) for the recall manipulation set, which test, either (a) the Day 2 test of Phase 2, which
    "original reports" and "shortly after study" point to, or (b) the Day 3 block without initial
    pairing that only Table 1 lists, or (c) both together. Reproduced when, under one combination,
    both values are within tolerance; partially reproduced when only one is; not reproduced
    otherwise.
''')
r('''    Phase 3; both readings of criterion-visualization-scores)''','''    Phase 3; both readings of the passes in criterion-visualization-scores)''')
r('''    shown in Phase 5; both readings of criterion-visualization-scores)''','''    shown in Phase 5; every reading of criterion-visualization-scores, of the passes and of the test)''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-31
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Opening comment, Table 1 lists a second study block of the recall manipulation set on Day 3 in the
    testing room, which the Methods text does not mention; added to the description of the data and
    to the inconsistencies.
  - trials-to-criterion, the criterion did not say which test is counted although Table 1 has two blocks
    with this set; it now names the Day 2 test, the one the quoted sentence describes.
  - criterion-visualization-scores, for the same reason the test the recall manipulation scores come from
    is open; added as readings (Day 2, Day 3, both). The localizer set's test is now placed during
    the anatomical scan, as Methods, Phase 3, paragraph 1 says.
  - phase5-below-full-recall, now refers to every reading of criterion-visualization-scores, because
    there are more than two.
  - localizer-five-targets-below-full-recall, now refers to the readings of the passes only, because the
    readings of the test concern the other set.
  - Not settled, the Discussion says responses were slower and classifier output lower than in the
    pre-reactivation memory test, but the Results report no comparison of Phase 6 with Phase 4. No
    claim is made of it; the change from Phase 4 to Phase 6 stays a variant of the Phase 6 claims.
  - Not settled, the Methods refer to Poppenk and Norman (2014) for how the classifier was run. That paper
    was not supplied, so voxel scaling before the classifier stays open, with readings.
  - Not settled, no figure image was supplied, so panel letters rest on the citations in the Results and
    the legends, and no value was checked against a figure.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/poppenk-2017.yaml paper/10.1162-jocn_a_01132.txt; awk 'length>104' claims/poppenk-2017.yaml; git status --short; python - <<'E'
import yaml,re
d=yaml.safe_load(open('claims/poppenk-2017.yaml'));t=open('paper/10.1162-jocn_a_01132.txt').read().replace('−','-')
for c in d['claims']:
  for s in c.get('statistics',[]):
    if 'statistic' in s:
      v=s['statistic']; q=c['quote'].replace('−','-')
      if v not in q or v not in t: print(c['id'],v)
print(d['checks'][0]['date'],len(d['checks'][0]['changes']))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re,textwrap
p='claims/poppenk-2017.yaml'
s=open(p).read()
for i in ('localizer-five-targets-below-full-recall','phase5-below-full-recall'):
    a=s.index('- id: '+i); b=s.index('  criterion: ',a); e=s.index('\n- id: ',b)
    t=' '.join(s[b:e].split())
    s=s[:b]+textwrap.fill(t,100,initial_indent='  ',subsequent_indent='    ',break_on_hyphens=False,break_long_words=False)+s[e:]
open(p,'w').write(s)
E
python tools/claims_check.py claims/poppenk-2017.yaml paper/10.1162-jocn_a_01132.txt; git diff --stat; git diff | grep '^[-+]' ; ls -la scripts | head
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file for `poppenk-2017` is ready for an attempt.** I set `ready: true` and added the `checks` entry.

**Checker:** `claims/poppenk-2017.yaml: 31 claims, 31 quotes, 48 statistical values, 0 problems`, both before and after my edits.

Statements, sources, statistics and expected values all agree with the paper's text, so none of them changed. No claim comes from outside this paper. I also checked what the file says about the Princeton MVPA Toolbox's ridge fit and default scoring against the code at the pinned commit, and it is right.

**Main problem found:** Table 1 lists a second study block for the 30-pair recall manipulation set, on Day 3 in the testing room. The Methods text never mentions it, and the file had missed it.

**Changes, by claim**
- **Opening comment:** describes the Day 3 block and lists it among the paper's inconsistencies.
- **`trials-to-criterion`:** names the Day 2 test as the one counted, because the quoted sentence describes that test. Any Day 3 count is shown apart.
- **`criterion-visualization-scores`:**
  - Which test the recall manipulation scores come from is now named as open, with three readings: Day 2, Day 3 or both.
  - The localizer set's test is now placed during the anatomical scan, as the Methods say.
- **`phase5-below-full-recall`:** now uses all of those readings.
- **`localizer-five-targets-below-full-recall`:** now uses only the readings about which test passes count, since the Day 2 or Day 3 question concerns the other set.

**Still open**
- **Phase 6 against Phase 4:** the Discussion says memory was weaker than in the pre-reactivation test, but the Results report no such comparison. It has no claim of its own and stays a variant of the Phase 6 claims.
- **Classifier details:** the Methods defer to Poppenk & Norman (2014), which was not supplied. Voxel scaling before the classifier therefore stays open, with readings to run.
- **Figures:** no figure images were supplied, so panel letters rest on the text and legends, and no value was checked against a figure.

Nothing was committed or pushed.

## End of run

14 turns, 2 minutes, $1.13 at API prices, result: success.
