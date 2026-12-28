# itti-2006 · recorder · run 51737199993

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | tail -5; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done; python tools/readme_row.py itti-2006; ls -la transcripts/itti-2006 attempts/itti-2006*; git status --short
```

**Agent calls Bash**

```bash
cat claims/itti-2006.yaml; grep -n -i -A40 'eye-1"' targets/dandisets.json | head -80; wc attempts/itti-2006-01.yaml transcripts/itti-2006/*.md
```

```
<persisted-output>
Output too large (39.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0bbea19-c8cc-4cbf-8455-391c6327ae1d/tool-results/blg9xrxl1.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (42.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0bbea19-c8cc-4cbf-8455-391c6327ae1d/tool-results/bqqlpa26l.txt

Preview (first 2KB):
# Claims for Itti (2006), Visual Cognition 14(4-8):959-984, on CRCNS eye-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
# only its description on crcns.org (paper/eye-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF). The
# extraction garbles "<" (as "B/"), ">=" (as "]/"), minus, degree and multiplication signs, so
# Tables 1 and 2 and Figures 1, 3, 4 and 5 were read from the rendered PDF pages. The paper has
# and cites no supplement.
#
# Code read: none. The paper links no code. It describes the model in outline and refers to Itti
# et al. (1998, 2003), Itti & Koch (2000, 2001a, 2001b) for the implementation; those papers were
# not supplied and were not read.
#
# Data the paper used (Methods, Human eye movement experiments).
# - A subset of a larger set of 50 clips and eight subjects, each watching some of the clips, with
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0bbea19-c8cc-4cbf-8455-391c6327ae1d/tool-results/blg9xrxl1.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 535 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c0bbea19-c8cc-4cbf-8455-391c6327ae1d/tool-results/bqqlpa26l.txt"
}
```

```
1	# Claims for Itti (2006), Visual Cognition 14(4-8):959-984, on CRCNS eye-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
4	# only its description on crcns.org (paper/eye-1.data-description.txt) was read.
5	#
6	# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF). The
7	# extraction garbles "<" (as "B/"), ">=" (as "]/"), minus, degree and multiplication signs, so
8	# Tables 1 and 2 and Figures 1, 3, 4 and 5 were read from the rendered PDF pages. The paper has
9	# and cites no supplement.
10	#
11	# Code read: none. The paper links no code. It describes the model in outline and refers to Itti
12	# et al. (1998, 2003), Itti & Koch (2000, 2001a, 2001b) for the implementation; those papers were
13	# not supplied and were not read.
14	#
15	# Data the paper used (Methods, Human eye movement experiments).
16	# - A subset of a larger set of 50 clips and eight subjects, each watching some of the clips, with
17	#   four to six valid traces per clip. The subset is 15 clips (309 to 2083 frames each, 13,770
18	#   frames in all, 7 min 37.0 s) and three traces per clip, 45 traces, 324,036 valid samples.
19	# - Clips: outdoor scenes, video games, television news, commercials, sports and other content.
20	#   Two clips were drawn at random from each category with at least two clips, except the last (14
[... 605 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/itti-2006-01.yaml",
 "limit": 600,
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: itti-2006-01
3	datasets:
4	- archive: crcns
5	  id: eye-1
6	  version: unversioned
7	  doi: 10.6080/K0TD9V7F
8	  relation: primary
9	paper: doi:10.1080/13506280500195672
10	date: 2026-12-22
11	entry: itti-2006
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/itti-2006-01.yaml",
 "offset": 601,
 "allow_large": true
}
```

```
601	  - '[feature maps] a, the sum of a category''s maps as it enters the saliency map. The integrated maps (b) give
602	    the same outcome.'
603	- claim: intensity-least-affected
604	  outcome: reproduced
605	  notebook: reproduce_itti_2006.ipynb
606	  output: claim:intensity-least-affected
607	  assumed: true
608	  notes: Intensity is the least affected feature (F = 324) and colour the second (361), with the other three above
609	    4,800. The verifier disagrees with this outcome and would record not reproduced. The result is fragile. On the
610	    same 45 traces it holds with one foveation constant of 530 or 640 pixels and with 400 pixels in NS.F and 640
611	    in S.F, and is reversed with one constant of 400 (colour 339, intensity 498). 11 of the 19 selections give the
612	    paper's order and 8 the reverse, as do the 31 clips together (colour 137, intensity 988), the features read
613	    after temporal integration, two of the four observers (JZ and RC), and two of the three ways to take one trace
614	    per clip. The constant has changed twice after scores were known. The first version used 400 in both variants
615	    (not reproduced), the second two constants (reproduced), and this one a single constant that fits Figures 3
616	    and 4b together best of those tried. The two F values are close here, where the paper has 32 and 1,015, so "a
617	    far second" does not hold. That intensity and colour are the two least affected features holds under every reading
618	    and selection. This claim uses the photograph, an outside input; the gaze and the clips are the data set's.
619	    Question for the paper's authors, what was the value of K, and which clips were used?
620	  deviations:
[... 520 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/itti-2006; cat author-report.md verifier-1-report.md author-revise-1-report.md
```

```
The attempt on Itti (2006) is finished: 11 claims reproduced, 5 partially, 4 not, and 1 blocked. The full clean run passed, `entry.py check` gives 0 errors, and the handover is built. Nothing is committed, and I did not verify my own work.

The paper's main finding holds: scores at gaze improve from raw clips (NS.NF) to foveated (NS.F) to shifted and embedded input (S.F), in all 45 traces. The sizes do not match, and a control I added weakens the paper's interpretation (section 2).

## 1. Outcomes
100% is chance and lower is better.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| valid-sample-count | reproduced | 320,469 samples (324,036); 13,770 frames (13,770) |
| gaze-stays-inside-display | not reproduced | 1,140 valid samples outside (0) |
| table1-three-humans-predict-one | partial | 76.34% (52.21) |
| table1-random-at-chance | reproduced, seed-sensitive | 100.02, 100.01, 99.94% |
| table1-nsnf-salience | partial | 83.24% (87.51) |
| table1-nsf-salience | partial | 77.06% (81.85) |
| table1-sf-salience | partial | 56.33% (77.24) |
| foveation-improves-salience | reproduced | −6.18 points (−5.66) |
| shifting-improves-salience | reproduced | a further −20.7 points (−4.6) |
| table1-features-above-chance | partial | all 15 above chance, 3 within tolerance |
| salience-better-than-each-feature | reproduced | 83.24% against 93.02% for the best feature |
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/itti-2006/{verifier-2-report,author-revise-2-report,claims-report,claims-check-report}.md; grep -n "Reproduced\|Partial\|(+" README.md | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'eye-1' in v for v in o.values()): print({k:(v if len(str(v))<1500 else str(v)[:1500]) for k,v in o.items()})
        for k,v in o.items():
            if 'eye-1' in k: print(k,str(v)[:2500])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
ls questions/itti* docs/agents/
```

```
Exit code 2
cat: transcripts/itti-2006/verifier-2-report.md: No such file or directory
cat: transcripts/itti-2006/author-revise-2-report.md: No such file or directory
cat: transcripts/itti-2006/claims-report.md: No such file or directory
cat: transcripts/itti-2006/claims-check-report.md: No such file or directory
grep: README.md: No such file or directory
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'targets/dandisets.json'
ls: cannot access 'questions/itti*': No such file or directory
ls: cannot access 'docs/agents/': No such file or directory
```

**Agent calls Bash**

```bash
cd  cat transcripts/itti-2006/{verifier-2-report,author-revise-2-report,claims-report,claims-check-report}.md; grep -rn "with_inputs\|(+" tools/readme_row.py | head -20; grep -n "| Reproduced\|eproduced |" README.md | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,k0=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if 'eye-1' in k or v=='eye-1' or v=='CRCNS:eye-1' or v=='crcns:eye-1': print(k0,k,str(o)[:3000])
            w(v,k)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat questions/itti*; grep -l -i "crcns" docs/pilot-notes/*.md | head -3; ls docs/agents/
```

```
Cell numbers count from 0. "R" is the second notebook, `readings_itti_2006.ipynb`.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold 21 claims, and the ids match. The record gives 11 reproduced, 6 partially reproduced, 3 not reproduced and 1 blocked. I agree with 20 and disagree with one.

| Claim | Recorded | Agree? | Basis |
|---|---|---|---|
| valid-sample-count | reproduced | yes | cell 12 |
| gaze-stays-inside-display | not reproduced | yes | cell 15 |
| table1-three-humans-predict-one | partially | yes | cell 47 |
| table1-random-at-chance | reproduced | yes, seed-sensitive as stated | cell 38: 4 of 5 seeds, 17 of 25 draws |
| table1-nsnf-salience | partially | yes | cells 25, 29: 4 of 19 selections within tolerance |
| table1-nsf-salience | partially | yes | cell 32; only T is within tolerance |
| table1-sf-salience | partially | yes | cell 35 |
| foveation-improves-salience | reproduced | yes | cell 41 |
| shifting-improves-salience | reproduced | yes | cell 44 |
| table1-features-above-chance | partially | yes | cell 57: 4 of 15 within tolerance |
| salience-better-than-each-feature | reproduced | yes | cell 60 |
| salience-better-than-intensity | reproduced | yes | cell 63 |
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "eye-1\|eye_1\|K0TD9V7F" targets/*.json | cut -c1-300 | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), str(d)[:600])
E
cat docs/agents/recorder.md; grep -n -i "crcns" -r targets --include=*.json -l | head; grep -rli "catalystneuro" docs/pilot-notes | wc -l
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/asari-2009-01.md; grep -n -i "failed\|session\|minutes\|deadlock" transcripts/itti-2006/verifier-*-report.md | head; ls entries/itti-2006; grep -n "minute" entries/itti-2006/README.md
```

```
targets/crcns.json:3071:   "id": "eye-1",
targets/crcns.json:3073:   "url": "http://crcns.org/data-sets/eye/eye-1",
targets/crcns.json:3074:   "doi": "10.6080/K0TD9V7F",
<class 'dict'> {'schema_version': 1, 'generated': '2026-12-21T00:16:19+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}, 'targets': [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral appro
You record a finished attempt in the reproduction registry, checked out in the current directory. The attempt on paper `{key}` (data: {dataset}) is `{attempt}` (entry `entries/{entry}`), and it has been through its verification rounds. Do not change the attempt, its claims or its entry.

1. Write the attempt's notes in a new file, `docs/pilot-notes/{attempt}.md`, headed `# {folder}, <first author's surname> et al. <year>` (for a repeat attempt, say so in the heading, as `docs/pilot-notes/knierim-2000-02.md` does). Change no other file but the summary of step 2. First read the five notes added most recently (`git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5`): yours follows their shape, length and tone. Write it from these sources only: `attempts/{attempt}.yaml`, the claims file in `{claims}`, the reports in `transcripts/{folder}/` (`author-report.md` and the `-report.md` files after it), and the entry for this dataset in `targets/dandisets.json`, whose `catalystneuro` field says whether CatalystNeuro converted it.
   - First paragraph: the outcome counts as `python tools/readme_row.py {folder}` prints them (it changes nothing), whether the verification rounds agreed,
[... 18 more lines not kept]
```

```
# asari-2009, Asari et al. 2009

Eight claims reproduced, five partially, five not reproduced and three
blocked, all three for missing data; six outcomes, the five Figure 8 claims
and `fig4-strf-performance-low`, rest on an assumption. The first
verification round agreed with 15 of the 21 outcomes as they stood and the
second with all 21; nothing was proposed after the second, so there was no
third round. CRCNS data sets carry no version, so the record gives
`unversioned` and the notebook prints the MD5 sums of `checksums.md5`. The
paper, Asari and Zador in the Journal of Neurophysiology (102:2638-2656),
records the membrane potential of A1 neurons in anesthetized rats by in vivo
whole-cell patch and MGB spikes in cell-attached mode while sequences of
sound fragments play, each fragment a probe for the one before it, and
reports that the response to a probe depends on its context for up to about
4 s, longer than the noise autocorrelation, that this cannot be captured by
models with short windows, that synaptic conductances show it too, that
amplitude and frequency changes act longer than AM, FM and higher-order
changes, and that in MGB it decays within about 80 ms. The claims were
written from a text extraction of the version of record, without the
supplement or rendered figures; the paper links no code, but its MATLAB
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cat > "$TMPDIR/n.txt" <<'E'
Four claims reproduced on the dataset, three partially and two not reproduced; the 12 claims that also use the paper's photograph of the room, for the shifted model variant (`with_inputs`), are counted apart, with seven reproduced, three partially reproduced, one not reproduced and one, `saccade-transients-seldom-in-saliency-map`, blocked as `methods_underspecified`, as the paper gives no measure of a transient. 17 outcomes rest on an assumption, on how the features combine, on filter details taken from the iLab Neuromorphic Vision Toolkit, which the paper does not cite, and for most on the foveation constant, and `table1-random-at-chance` and `table2-variant-barely-affects-random` are sensitive to the seed. The first verification round agreed with all 21 outcomes; in reply the author changed the foveation setting, which moved `intensity-least-affected` from not reproduced to reproduced. The second round agreed with 20 outcomes and would have recorded that one as not reproduced; the author kept it with the disagreement recorded, and nothing was proposed after it, so there was no third round. The dataset is recorded as `unversioned`. The paper, Itti in Visual Cognition (14(4-8):959-984), compares a saliency model with the gaze of people watching video clips, on a score where 100% is chance and lower is better, and reports that the model predicts gaze better as its input becomes more realistic: 87.51% on the raw frames (NS.NF), 81.85% with a foveation filter at the eye position (NS.F) and 77.24% with the frames also embedded in a photograph of the room and shifted to the eye (S.F), against 52.21% for a map made from the gaze of three other observers. The claims were written from the version of record; the paper has no supplement and links no code, and it does not list its 15 clips and 45 traces. Nineteen selections follow its rule with exactly 13,770 frames, and the one used was drawn with a seed before any score was computed; it gives 320,469 valid samples against 324,036. The order of the three variants reproduces, with 83.24, 78.51 and 61.06%, each step in all 45 trace means and in all 19 selections, but the three scores are outside their tolerances, S.F by far, and are partial. A control with gaze taken from another clip still gains 4.18 points from foveation (5.22 with the right gaze) and a further 11.11 from shifting (20.46), so much of the gain does not depend on where people looked in that clip. Salience scores better than each feature and than intensity alone, foveation improves flicker and orientation most, and the heavier human tail of Figure 5 grows with realism. All 15 feature scores are better than at random locations, but three are within tolerance, and from NS.F to S.F intensity and orientation improve where the paper has them slightly worse. The human-derived map gives 76.34%, with no reading below 70.43%, and S.F scores better than it, so `all-variants-between-humans-and-chance` is not reproduced; the cause of neither score was found. `foveation-intensity-unchanged` is not reproduced because a change of -0.22 points gives p below 1e-300 on about 320,000 samples. `intensity-least-affected` is fragile: intensity has F = 324 and colour 361, 8 of the 19 selections give the reverse order, and so does a coarsest foveation level at 400 pixels. Round 1 found that the readings tables used another claim's random draws, that the foveation constant the figures support had not been run for NS.F, that the 240 Hz reading cannot test motion and that only two of the 19 selections had been scored; in reply each claim got its own draws, all 19 were scored and a second notebook was added for the readings. Round 2 found that the new main setting used two foveation constants where the paper has one, and that several sentences were not supported by the outputs; the main setting became 530 pixels in both variants, the third setting used and chosen after scores were known, a third notebook runs the other constants on the same 45 traces, and the sentences were corrected or removed. One question went to a reader in `questions/itti-2006.yaml`, on the claims file's readings of the foveation constant. A development script deadlocked and cost the author about an hour; the notebook ran in 53.5 minutes at first, close to the 60-minute limit, and the three notebooks in 56, 40 and 14 minutes at the end. To fit the limit, the 240 Hz refresh and the darker photograph were run on the first 120 frames of one trace per clip, and all 235 traces were scored only on the raw clips.

The header of every trace gives 260 as the number of samples to drop before the clip, while the README says both to drop 260 and that the first frame is at sample 271; the eye positions in the paper's Figure 3 fit 268 to 270 samples dropped and not 260, so a user who follows the header is 10 samples (42 ms) early, and the paper gives a third value, 1206 ms or 289 samples (minor). The traces hold valid gaze samples outside the 640 x 480 display (2,947 of 1,729,489, 0.17%; 1,140 in the main selection), as the README warns, where the paper says its recordings contained no such instance (minor). Neither the paper nor the dataset says which 15 clips and 45 traces were analysed, and three claims change outcome with the clips: `table1-nsnf-salience` is within tolerance in 4 of the 19 selections, `table1-nsf-salience` in 10, and `intensity-least-affected` is reproduced in 11. In the paper, the foveation constant is not given, and no single distance fits both Figure 4b (400 pixels) and Figure 3 (600 to 800) best; the Methods describe no competition across features where the legend of Figure 1 speaks of it, and the map of Figure 4a fits a model with competition within categories (correlation 0.906) or also across them (0.936) better than the one the Methods describe (0.741); and the number of observers is three, four or eight in different places. The questions put to the paper's author are which clips, traces and valid samples were used, whether samples outside the display were removed, what the foveation constant was and whether it was the same for both input sizes, whether features competed across categories, how the human-derived blobs were sized, combined and blurred and who the fourth observer was, how dark the photograph was, whether the integrators were in eye or screen coordinates, and how saccade transients were identified.

The author's points on the protocol: outside inputs can be pinned only by a DOI or a commit, and the photograph, in an archived PDF, was pinned by its Wayback timestamp and a SHA-256; it does not say which of two equally valid clip selections decides, and the first one drawn was used; one set of random locations serves several claims, and each claim was given its own draws; the 0.1-point tolerance on random scores is only about 2.5 SD of the draw, and was applied as written; running every reading does not fit in 60 minutes, and the costly ones were run on one trace per clip; editing text forces a full re-run, so the conclusions were written from development runs and the clean run was checked to print the same output; the claims file says to follow the Methods where Figure 4a contradicts them, and the literal Methods version is shown as a reading; it has no place for controls that no claim asks for, and the one run here was recorded as a finding about the paper; and the dataset page shows no DOI, which was confirmed at DataCite.
E
python - <<'E'
import os,textwrap
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
open('docs/pilot-notes/itti-2006-01.md','w').write('# itti-2006, Itti et al. 2006\n\n'.replace('Itti et al.','Itti et al.')+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t)+'\n')
s="""The paper's main finding, that a saliency model predicts gaze on video better as its input becomes more realistic, held up in this data. Scores improved from raw clips to foveated frames to frames shifted to the eye, but a control with gaze from another clip kept much of the gain. Gaze also fell on more salient places than chance, though most scores missed the paper's values, as it does not list its clips or give its foveation constant. The most realistic variant did not land half-way between chance and prediction from other observers' gaze: it beat that prediction, whose method is not fully described. Of the minor claims, most on individual features held at least in part, and one on saccade transients could not be tested."""
open('summaries/itti-2006-01.md','w').write(s+'\n')
print(len(s.split()))
E
cat docs/pilot-notes/itti-2006-01.md; grep -n -i "rather\|—\|\*\*" docs/pilot-notes/itti-2006-01.md summaries/itti-2006-01.md; git status --short docs summaries; grep -h "^# " docs/pilot-notes/*.md | grep -v "et al\." | head -5; tail -c 50 summaries/adams-2017-01.md | xxd | tail -1
```

```
127
# itti-2006, Itti et al. 2006

Four claims reproduced on the dataset, three partially and two not reproduced;
the 12 claims that also use the paper's photograph of the room, for the shifted
model variant (`with_inputs`), are counted apart, with seven reproduced, three
partially reproduced, one not reproduced and one,
`saccade-transients-seldom-in-saliency-map`, blocked as
`methods_underspecified`, as the paper gives no measure of a transient. 17
outcomes rest on an assumption, on how the features combine, on filter details
taken from the iLab Neuromorphic Vision Toolkit, which the paper does not cite,
and for most on the foveation constant, and `table1-random-at-chance` and
`table2-variant-barely-affects-random` are sensitive to the seed. The first
verification round agreed with all 21 outcomes; in reply the author changed the
foveation setting, which moved `intensity-least-affected` from not reproduced
to reproduced. The second round agreed with 20 outcomes and would have recorded
that one as not reproduced; the author kept it with the disagreement recorded,
and nothing was proposed after it, so there was no third round. The dataset is
recorded as `unversioned`. The paper, Itti in Visual Cognition
(14(4-8):959-984), compares a saliency model with the gaze of people watching
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
s="""The paper's main finding, that a saliency model predicts gaze on video better as its input becomes more realistic, held up in this data. A control with gaze from another clip kept much of the gain, so part of it does not reflect where people looked. Gaze fell on more salient places than chance, but the scores missed the paper's values, which depend on clips and a foveation constant it does not give. The most realistic variant did not land half-way between chance and prediction from other observers' gaze: it beat that prediction, whose method is not fully described. Most minor claims on single features held at least in part, and one on saccade transients could not be tested."""
open('summaries/itti-2006-01.md','w').write(s+'\n')
print(len(s.split()))
p='docs/pilot-notes/itti-2006-01.md'
t=open(p).read()
a="the 12 claims that also use the paper's photograph"
assert a in t
open(p,'w').write(t.replace(a,"the 12 claims that also need the paper's photograph"))
E
git status --short docs summaries; sed -n 1,8p docs/pilot-notes/itti-2006-01.md
```

```
119
?? docs/pilot-notes/itti-2006-01.md
?? summaries/itti-2006-01.md
# itti-2006, Itti et al. 2006

Four claims reproduced on the dataset, three partially and two not reproduced;
the 12 claims that also need the paper's photograph of the room, for the shifted
model variant (`with_inputs`), are counted apart, with seven reproduced, three
partially reproduced, one not reproduced and one,
`saccade-transients-seldom-in-saliency-map`, blocked as
`methods_underspecified`, as the paper gives no measure of a transient. 17
```

**Agent**

# itti-2006, Itti et al. 2006

Four claims reproduced on the dataset, three partially and two not reproduced; the 12 claims that also need the paper's photograph of the room, for the shifted model variant (`with_inputs`), are counted apart, with seven reproduced, three partially reproduced, one not reproduced and one, `saccade-transients-seldom-in-saliency-map`, blocked as `methods_underspecified`, as the paper gives no measure of a transient. 17 outcomes rest on an assumption, on how the features combine, on filter details taken from the iLab Neuromorphic Vision Toolkit, which the paper does not cite, and for most on the foveation constant, and `table1-random-at-chance` and `table2-variant-barely-affects-random` are sensitive to the seed. The first verification round agreed with all 21 outcomes; in reply the author changed the foveation setting, which moved `intensity-least-affected` from not reproduced to reproduced. The second round agreed with 20 outcomes and would have recorded that one as not reproduced; the author kept it with the disagreement recorded, and nothing was proposed after it, so there was no third round. The dataset is recorded as `unversioned`. The paper, Itti in Visual Cognition (14(4-8):959-984), compares a saliency model with the gaze of people watching video clips, on a score where 100% is chance and lower is better, and reports that the model predicts gaze better as its input becomes more realistic: 87.51% on the raw frames (NS.NF), 81.85% with a foveation filter at the eye position (NS.F) and 77.24% with the frames also embedded in a photograph of the room and shifted to the eye (S.F), against 52.21% for a map made from the gaze of three other observers. The claims were written from the version of record; the paper has no supplement and links no code, and it does not list its 15 clips and 45 traces. Nineteen selections follow its rule with exactly 13,770 frames, and the one used was drawn with a seed before any score was computed; it gives 320,469 valid samples against 324,036. The order of the three variants reproduces, with 83.24, 78.51 and 61.06%, each step in all 45 trace means and in all 19 selections, but the three scores are outside their tolerances, S.F by far, and are partial. A control with gaze taken from another clip still gains 4.18 points from foveation (5.22 with the right gaze) and a further 11.11 from shifting (20.46), so much of the gain does not depend on where people looked in that clip. Salience scores better than each feature and than intensity alone, foveation improves flicker and orientation most, and the heavier human tail of Figure 5 grows with realism. All 15 feature scores are better than at random locations, but three are within tolerance, and from NS.F to S.F intensity and orientation improve where the paper has them slightly worse. The human-derived map gives 76.34%, with no reading below 70.43%, and S.F scores better than it, so `all-variants-between-humans-and-chance` is not reproduced; the cause of neither score was found. `foveation-intensity-unchanged` is not reproduced because a change of -0.22 points gives p below 1e-300 on about 320,000 samples. `intensity-least-affected` is fragile: intensity has F = 324 and colour 361, 8 of the 19 selections give the reverse order, and so does a coarsest foveation level at 400 pixels. Round 1 found that the readings tables used another claim's random draws, that the foveation constant the figures support had not been run for NS.F, that the 240 Hz reading cannot test motion and that only two of the 19 selections had been scored; in reply each claim got its own draws, all 19 were scored and a second notebook was added for the readings. Round 2 found that the new main setting used two foveation constants where the paper has one, and that several sentences were not supported by the outputs; the main setting became 530 pixels in both variants, the third setting used and chosen after scores were known, a third notebook runs the other constants on the same 45 traces, and the sentences were corrected or removed. One question went to a reader in `questions/itti-2006.yaml`, on the claims file's readings of the foveation constant. A development script deadlocked and cost the author about an hour; the notebook ran in 53.5 minutes at first, close to the 60-minute limit, and the three notebooks in 56, 40 and 14 minutes at the end. To fit the limit, the 240 Hz refresh and the darker photograph were run on the first 120 frames of one trace per clip, and all 235 traces were scored only on the raw clips.

The header of every trace gives 260 as the number of samples to drop before the clip, while the README says both to drop 260 and that the first frame is at sample 271; the eye positions in the paper's Figure 3 fit 268 to 270 samples dropped and not 260, so a user who follows the header is 10 samples (42 ms) early, and the paper gives a third value, 1206 ms or 289 samples (minor). The traces hold valid gaze samples outside the 640 x 480 display (2,947 of 1,729,489, 0.17%; 1,140 in the main selection), as the README warns, where the paper says its recordings contained no such instance (minor). Neither the paper nor the dataset says which 15 clips and 45 traces were analysed, and three claims change outcome with the clips: `table1-nsnf-salience` is within tolerance in 4 of the 19 selections, `table1-nsf-salience` in 10, and `intensity-least-affected` is reproduced in 11. In the paper, the foveation constant is not given, and no single distance fits both Figure 4b (400 pixels) and Figure 3 (600 to 800) best; the Methods describe no competition across features where the legend of Figure 1 speaks of it, and the map of Figure 4a fits a model with competition within categories (correlation 0.906) or also across them (0.936) better than the one the Methods describe (0.741); and the number of observers is three, four or eight in different places. The questions put to the paper's author are which clips, traces and valid samples were used, whether samples outside the display were removed, what the foveation constant was and whether it was the same for both input sizes, whether features competed across categories, how the human-derived blobs were sized, combined and blurred and who the fourth observer was, how dark the photograph was, whether the integrators were in eye or screen coordinates, and how saccade transients were identified.

The author's points on the protocol: outside inputs can be pinned only by a DOI or a commit, and the photograph, in an archived PDF, was pinned by its Wayback timestamp and a SHA-256; it does not say which of two equally valid clip selections decides, and the first one drawn was used; one set of random locations serves several claims, and each claim was given its own draws; the 0.1-point tolerance on random scores is only about 2.5 SD of the draw, and was applied as written; running every reading does not fit in 60 minutes, and the costly ones were run on one trace per clip; editing text forces a full re-run, so the conclusions were written from development runs and the clean run was checked to print the same output; the claims file says to follow the Methods where Figure 4a contradicts them, and the literal Methods version is shown as a reading; it has no place for controls that no claim asks for, and the one run here was recorded as a finding about the paper; and the dataset page shows no DOI, which was confirmed at DataCite.

---

The paper's main finding, that a saliency model predicts gaze on video better as its input becomes more realistic, held up in this data. A control with gaze from another clip kept much of the gain, so part of it does not reflect where people looked. Gaze fell on more salient places than chance, but the scores missed the paper's values, which depend on clips and a foveation constant it does not give. The most realistic variant did not land half-way between chance and prediction from other observers' gaze: it beat that prediction, whose method is not fully described. Most minor claims on single features held at least in part, and one on saccade transients could not be tested.

## End of run

14 turns, 1 minutes, $1.15 at API prices, result: success.
