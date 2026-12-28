# sandler-2017 · recorder · run 51835014014

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls -la transcripts/sandler-2017 summaries | head -40; python tools/readme_row.py sandler-2017; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        s=json.dumps(o)
        if 'n410t' in s and not any(isinstance(v,(dict,list)) and 'n410t' in json.dumps(v) for v in o.values()): print(s)
        else: [w(v) for v in o.values()]
    elif isinstance(o,list): [w(v) for v in o]
w(d)
E
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/448e68dc-78f4-4cac-8928-62b18da7d4e9/tool-results/bsogs171p.txt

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

**Agent calls Bash**

```bash
wc -c attempts/sandler-2017-01.yaml claims/sandler-2017.yaml transcripts/sandler-2017/*; cat claims/sandler-2017.yaml transcripts/sandler-2017/author-report.md
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/448e68dc-78f4-4cac-8928-62b18da7d4e9/tool-results/bwau2ekbm.txt

Preview (first 2KB):
 48917 attempts/sandler-2017-01.yaml
 49831 claims/sandler-2017.yaml
  5006 transcripts/sandler-2017/author-report.md
  2975 transcripts/sandler-2017/author-revise-1-report.md
 77210 transcripts/sandler-2017/author-revise-1.md
  2292 transcripts/sandler-2017/author-revise-2-report.md
 56943 transcripts/sandler-2017/author-revise-2.md
109302 transcripts/sandler-2017/author.md
  3144 transcripts/sandler-2017/claims-check-report.md
 24166 transcripts/sandler-2017/claims-check.md
  3402 transcripts/sandler-2017/claims-report.md
 57465 transcripts/sandler-2017/claims.md
  9664 transcripts/sandler-2017/verifier-1-report.md
 24131 transcripts/sandler-2017/verifier-1.md
  8021 transcripts/sandler-2017/verifier-2-report.md
 30715 transcripts/sandler-2017/verifier-2.md
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/sandler-2017-01.yaml"
}
```

```
1	schema_version: 3
2	id: sandler-2017-01
3	datasets:
4	- archive: dryad
5	  id: n410t
6	  version: '21633'
7	  doi: 10.5061/dryad.n410t
8	  relation: primary
9	paper: doi:10.1371/journal.pcbi.1005624
10	date: 2026-12-25
11	entry: sandler-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 821 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/448e68dc-78f4-4cac-8928-62b18da7d4e9/tool-results/bsogs171p.txt"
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
[... 531 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/sandler-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Sandler et al. (2017), "Cannabinoids disrupt memory encoding by
2	# functionally isolating hippocampal CA1 from CA3", PLoS Comput Biol, doi:10.1371/journal.pcbi.1005624,
3	# on DRYAD:n410t (doi:10.5061/dryad.n410t).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The published article as served by Europe PMC (PMC5521875, open access JATS), with main
8	# text, Methods and legends of Figures 1 to 5 and S1 to S6, and the supplement "Supplementary
9	# methods" (pcbi.1005624.s001.pdf, 7 pages, called SM below). No PDF of the article was supplied, so
10	# the figures were not seen. No claim rests on a value read from a figure. The JATS text drops
11	# equation 1 of the main text; SM equation 3 gives the same model.
12	#
13	# Code. The paper links no code, so nothing below is settled by code.
14	#
15	# Data the paper used, as it reports them. 6 male Long-Evans rats, 4 to 6 months old, trained on a
16	# two-lever spatial delayed-nonmatch-to-sample (DNMS) task. Sample phase (left or right lever
17	# extended, 50% each, and pressed, the sample response), delay of 1 to 30 s with a nosepoke, then
18	# nonmatch phase (both levers, the opposite one is correct). 80 to 100 trials per daily 1 h session.
19	# 16 to 25 sessions per rat, "roughly evenly divided between control and THC sessions" (Methods,
20	# Experimental procedures). THC sessions follow 1 mg/kg i.p. THC by about 10 min; control sessions
[... 745 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/sandler-2017; cat author-report.md author-revise-1-report.md author-revise-2-report.md claims-report.md claims-check-report.md
```

```
The attempt is finished, but the registry's plain check fails on one line, so **the pull request's check will probably fail too** (point 1 under "Protocol problems"). With the checker's own exception for a dataset folder set, it gives 0 errors and the notebook passes. The verifier handover is built, and I committed nothing.

## 1. Outcomes (31 claims)

| Claim | Outcome | Result (paper's value) |
|---|---|---|
| `fig3a-feedforward-theta-unchanged` | reproduced | P = 0.34 (.61) |
| `feedforward-ei-unchanged` | reproduced | P = 0.24 (.14) |
| `fig4a-feedforward-gpdm-shapes` | reproduced, assumed | 95.2% of the first mode's energy in the first bin; second mode peaks at 7.81 Hz; third starts with an inhibitory phase |
| `fig4b-feedback-gpdm-shapes` | reproduced, assumed | third mode's trough at 7.81 Hz (8 Hz) |
| `fig3ab-filter-theta-peaks` | partially reproduced, assumed | clear feedback peaks; feedforward peak very weak in control, absent under THC |
| `fig3b-feedback-theta-reduced` | partially reproduced, assumed | 13.1% lower, P = 0.022 (20.8%, P < .001) |
| `feedback-ei-increased` | partially reproduced | +0.41 points, P = 0.043 (3.5%, P = .022) |
| `three-gpdms-sufficient` | blocked, `methods_underspecified` | three modes hold 97.1% (feedforward) and 91.9% (feedback) |
| `fig2-example-system` | blocked, `metadata_insufficient` | 4 filters fit the description; none can be identified as the example |
| the other 22 | blocked, `data_missing` | for `mvar-significant-models`, both filter counts match exactly (2139 and 707) |

## 2. The dataset
**What was found**
- **Missing data (major):** it holds only the estimated filters and the global principal dynamic modes (gPDMs). There are no spike trains, behaviour or insignificant models, although the paper says all data are on Dryad.
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/sandler-2017; cat verifier-1-report.md verifier-2-report.md; cd ../..; ls summaries | head; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done
```

```
/bin/bash: line 1: cd: transcripts/sandler-2017: No such file or directory
## A. Outcomes

The claims file has 31 claims. The notebook tests 7, runs 1 without a usable rule, and treats the other 23 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig3b-feedback-theta-reduced | partially_reproduced | Cell 17 base: -13.1%, P = .022. The direction and P < .05 hold, but the size is outside 20.8 ± 2.08. It depends on the reading (B1). |
| fig3a-feedforward-theta-unchanged | reproduced | Rule N. Cell 20 base gives P = .336 (+3.8%). Every variant gives P ≥ .288. |
| fig3ab-filter-theta-peaks | partially_reproduced | Cell 22 base: both feedback averages peak in 4 to 9 Hz (8.06 and 8.54 Hz), but in neither case in 4 to 7 Hz. Feedforward control has a 1.7% bump at 6.59 Hz, and feedforward THC has no peak. |
| feedforward-ei-unchanged | reproduced | Rule N. Cell 24 gives P = .236, and .253 and .237 under the two area checks. |
| feedback-ei-increased | partially_reproduced | Cell 26: increase with P = .043 (.032 and .020 in the checks). The size is 0.41 points or 0.43%, against 3.5 ± 0.35. The differences of means (0.83) and medians (1.35) also miss. |
| fig4a-feedforward-gpdm-shapes | reproduced | Cell 28 base: (a) 95.2% of the energy is in bin 1. (b) The highest local maximum is 7.81 Hz, inside 4 to 9 Hz only. (c) Bins 2 to 8 are negative. Part (c) needs a lenient reading (B3). |
| fig4b-feedback-gpdm-shapes | reproduced | Cell 30 base: mode 3 has its trough at 7.81 Hz (8 ± 0.8), and mode 1 has a local maximum at 7.32 Hz, inside 4 to 9 Hz only. The deposited modes agree (7.57 and 7.57 Hz). |
| three-gpdms-sufficient | blocked: methods_underspecified | Cell 32: three modes hold 97.1% (feedforward) and 91.9% (feedback) of the sum of squares. Common rules keep 1 to 6 modes, and the paper gives no rule. |
| mvar-significant-models | blocked: data_missing | The counts 2139 and 707 match exactly (cells 3 and 34). The 1068 models and the 66% cannot be tested, and the cr
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
pwd; cd  grep -n -i -B12 -A25 'n410t' targets/dandisets.json | cut -c1-600; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d),list(d)[:5] if isinstance(d,dict) else d[0])"; grep -rl n410t targets; cat docs/agents/recorder.md | head -80; for f in alvarez-estevez-2022-01 arsenault-2019-01 azcorra-2023-01; do cat summaries/$f.md; done; git status --short
```

```
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
targets/dryad.json
You record a finished attempt in the reproduction registry, checked out in the current directory. The attempt on paper `{key}` (data: {dataset}) is `{attempt}` (entry `entries/{entry}`), and it has been through its verification rounds. Do not change the attempt, its claims or its entry.

1. Write the attempt's notes in a new file, `docs/pilot-notes/{attempt}.md`, headed `# {folder}, <first author's surname> et al. <year>` (for a repeat attempt, say so in the heading, as `docs/pilot-notes/knierim-2000-02.md` does). Change no other file but the summary of step 2. First read the five notes added most recently (`git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5`): yours follows their shape, length and tone. Write it from these sources only: `attempts/{attempt}.yaml`, the claims file in `{claims}`, the reports in `transcripts/{folder}/` (`author-report.md` and the `-report.md` files after it), and the entry for this dataset in `targets/dandisets.json`, whose `catalystneuro` field says whether CatalystNeuro converted it.
   - First paragraph: the outcome counts as `python tools/readme_row.py {folder}` prints them (it changes nothing), whether the verification rounds agreed, and in a sentence or two what the paper is and which claims could and could not be tested.
   - Second paragraph: the findings about the dataset, the most consequential first. If the `catalystneuro` field is not empty, open with "The dataset was converted by CatalystNeuro (<repository>)." Keep every number you give exactly as the record states it.
   - Last paragraph: the author's points on the protocol, from the author's report, as one sentence listing them.
   - Anything unusual about how the run went (a failed step, a third round) goes in a sentence where it fits.

2. Write the attempt's summary in a new file, `summaries/{attempt}.md`: one paragraph of at most five short sen
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B8 -A25 'n410t' targets/dryad.json | cut -c1-500; grep -n '"catalystneuro"' targets/dryad.json | sort | uniq -c | head -3; grep -L "converted by CatalystNeuro" docs/pilot-notes/*.md | wc -l
```

```
3083-     "relation": "primary_article",
3084-     "resource_type": "JournalArticle",
3085-     "preprint": false
3086-    }
3087-   ],
3088-   "catalystneuro": []
3089-  },
3090-  {
3091:   "id": "n410t",
3092-   "name": "Cannabinoids disrupt memory encoding by functionally isolating hippocampal CA1 from CA3",
3093:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.n410t",
3094:   "doi": "10.5061/dryad.n410t",
3095-   "published_version": "21633",
3096-   "version_number": 1,
3097-   "published": "2018-06-21",
3098-   "license": "https://spdx.org/licenses/CC0-1.0.html",
3099-   "asset_count": 2,
3100-   "size_gb": 0.0017,
3101-   "data_standards": [
3102-    "mat",
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json
d=json.load(open('targets/dryad.json'))
print([t['catalystneuro'] for t in d['targets'] if t['id']=='n410t'])"
cat > $TMPDIR/n.txt <<'E'
Four claims reproduced on the dataset, three partially and 24 blocked, 22 for missing data, `fig2-example-system` for insufficient metadata and `three-gpdms-sufficient` as `methods_underspecified`. Four outcomes rest on an assumption, `fig3ab-filter-theta-peaks`, `fig3b-feedback-theta-reduced`, `fig4a-feedforward-gpdm-shapes` and `fig4b-feedback-gpdm-shapes`: theta as 4 to 9 Hz for the peaks and mode shapes, a zero-padded 1024-point transform and normalised power for the filter spectra, and filters not scaled before the decomposition for the modes. Both verification rounds agreed with all 31 outcomes, no outcome changed, and there was no third round. It pins version 21633, the only version listed. The paper, Sandler et al., "Cannabinoids disrupt memory encoding by functionally isolating hippocampal CA1 from CA3" (PLoS Computational Biology, 10.1371/journal.pcbi.1005624), records CA3 and CA1 neurons in six rats performing a delayed-nonmatch-to-sample task with and without THC, fits models with feedforward filters from CA3 to CA1 and feedback filters of each CA1 neuron's own past, reduces the filters to global principal dynamic modes (gPDMs), and reports that THC lowers performance, theta power and the number of connected CA3 and CA1 pairs, and that changes in the filters go with the behavioural deficit. The claims were written from the version of record and its supplementary methods without the figures; the paper links no code. Only claims on the deposited filters could be tested, so the estimation of the filters from spikes is not, and every claim on behaviour, firing rates, sample-presentation cells, spike train theta, the share of significant models, connected pairs or correlation with behaviour is blocked. The seven tested claims depend on `mvar-significant-models`, which is blocked because the 1068 models and the 66% cannot be checked, though its counts of 2139 feedforward and 707 feedback filters match exactly. THC leaves feedforward theta power (P = 0.34) and the feedforward excitatory index (P = 0.24) unchanged, as in the paper. The first feedforward mode has 95.2% of its energy in the first 4 ms bin, the second peaks at 7.81 Hz and the third begins with an inhibitory phase, though its first bin is slightly positive, which read strictly would make the claim partial; the third feedback mode has its trough at 7.81 Hz against 8 Hz. Feedback theta power is 13.1% lower under THC (P = 0.022) against 20.8% (P < .001). That outcome depends on the spectrum, which the paper does not describe: 75 and 128 points give 19.8% and 19.6%, which would be reproduced, and unnormalised power does not differ (P = 0.96), which would be not reproduced. The feedback excitatory index rises by 0.41 percentage points (P = 0.043) against 3.5%, and P is 0.065 or more if filters near each other in the file may be related. The average feedback spectra peak at 8.06 and 8.54 Hz, but the feedforward peak is weak in control and absent under THC, and with theta as 4 to 7 Hz the claim would be not reproduced. Round 1 found that the notebook did not state how far the feedback theta outcome depends on the transform, that the peaks seen with each filter's mean removed are artefacts, that the reading used for the third feedforward mode was not named, and that a test of mode strengths that could be run was left out; in reply every length from 75 to 256 points was run, which showed the match to be an effect of the frequency grid, decays without oscillation were added as a check, both readings were printed, and the strengths of all six modes were compared. Round 2 found sentences the outputs did not support, among them one that treated feedback filters as clearly related to their neighbours, which were corrected. The author's work took about 10 minutes, and the notebook ran in 13 s at first and 20 s at the end. The first verifier handover left one conclusion and the summary in and was rebuilt, and the registry's plain check failed on the `/tmp/dryad` path until the helper module was rewritten in the first revision.

The dataset holds only the estimated filters and modes: the spike trains, the event times and behaviour of the task, and the models that were not significant are absent, while the paper's data statement says that all data are on Dryad, which blocks 22 of 31 claims (major). No filter has a label for its animal, session, CA1 neuron, CA3 neuron or model, so session averages cannot be formed and a model's feedforward and feedback filters cannot be put together (major); neighbouring feedforward filters are more alike than in a shuffled order (mean cosine 0.247 against 0.153 in control, 0.216 against 0.136 under THC), but the README does not say what the order is. The columns of `feedforward_PDMs` and `feedback_PDMs` are in reverse order, column 3 being the first gPDM of Figure 4, and the README does not say so (minor). The deposited gPDMs equal the singular vectors of the THC filters alone, to numerical precision, where the paper says that one set was estimated from all control and THC filters; the modes of all filters differ little from them (cosines 0.979 to 1.000 feedforward, 0.997 to 0.998 feedback) (minor). The paper does not give the number of Laguerre functions, which the deposited filters show was six, or say whether filters were scaled before the decomposition, which the deposited modes show they were not. Four questions are put to the paper's authors: how the filter spectra were computed, normalised and averaged, how the 3.5% rise in the feedback excitatory index was computed, by what rule three gPDMs were found sufficient, and whether the gPDMs of Figure 4 and the strengths correlated with behaviour were taken from THC filters only.

The author's points on the protocol: `docs/archives/dryad.md` tells notebooks to read `/tmp/dryad`, but `tools/entry.py` rejects any `/tmp` path; the protocol blocks any claim that depends on a blocked one, and seven that depend on `mvar-significant-models` were tested because their filters are deposited; it has no outcome for a claim with some numbers that match and others that cannot be checked; it does not cover datasets that hold results in place of recordings, which was recorded as a deviation on each tested claim; the claims file does not list the filter spectrum method as open though it changes an outcome, and it was handled under step 1.6; `dryad.md` asks in one line for SHA-256 where Dryad lists only MD5 here; and the handover removes only cells that begin with "**Result:" or "## Summary", which the protocol does not say.
E
python - <<'E'
import textwrap,os
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
open('docs/pilot-notes/sandler-2017-01.md','w').write('# sandler-2017, Sandler et al. 2017\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t)+'\n')
s="""Most of the paper's main findings, that THC impairs memory performance, weakens theta firing in CA3 and CA1 and reduces CA3 to CA1 connections, could not be tested, because the dataset holds fitted model filters but no spike trains or behavior. In those filters, THC left feedforward theta power unchanged, and the main feedforward and feedback modes had the shapes the paper describes. THC's reduction of feedback theta power held in direction but was smaller, 13.1% against 20.8%, and its size depends on a spectrum method the paper does not describe. The rise in feedback excitation was also much smaller than reported. The links between filter changes and memory deficits could not be tested."""
print(len(s.split()))
open('summaries/sandler-2017-01.md','w').write(s+'\n')
E
grep -niE '—|\brather\b' docs/pilot-notes/sandler-2017-01.md summaries/sandler-2017-01.md; cat docs/pilot-notes/sandler-2017-01.md; git status --short docs summaries
```

```
[[]]
114
# sandler-2017, Sandler et al. 2017

Four claims reproduced on the dataset, three partially and 24 blocked, 22 for
missing data, `fig2-example-system` for insufficient metadata and
`three-gpdms-sufficient` as `methods_underspecified`. Four outcomes rest on an
assumption, `fig3ab-filter-theta-peaks`, `fig3b-feedback-theta-reduced`,
`fig4a-feedforward-gpdm-shapes` and `fig4b-feedback-gpdm-shapes`: theta as 4 to
9 Hz for the peaks and mode shapes, a zero-padded 1024-point transform and
normalised power for the filter spectra, and filters not scaled before the
decomposition for the modes. Both verification rounds agreed with all 31
outcomes, no outcome changed, and there was no third round. It pins version
21633, the only version listed. The paper, Sandler et al., "Cannabinoids
disrupt memory encoding by functionally isolating hippocampal CA1 from CA3"
(PLoS Computational Biology, 10.1371/journal.pcbi.1005624), records CA3 and CA1
neurons in six rats performing a delayed-nonmatch-to-sample task with and
without THC, fits models with feedforward filters from CA3 to CA1 and feedback
filters of each CA1 neuron's own past, reduces the filters to global principal
dynamic modes (gPDMs), and reports that THC lowers performance, theta power and
[... 74 more lines not kept]
```

**Agent**

I've written both files, and nothing is committed. This dataset has no entry in `targets/dandisets.json`. I used its entry in `targets/dryad.json` instead; the `catalystneuro` field there is empty, so the CatalystNeuro sentence is left out.

`docs/pilot-notes/sandler-2017-01.md`:

# sandler-2017, Sandler et al. 2017

Four claims reproduced on the dataset, three partially and 24 blocked, 22 for missing data, `fig2-example-system` for insufficient metadata and `three-gpdms-sufficient` as `methods_underspecified`. Four outcomes rest on an assumption, `fig3ab-filter-theta-peaks`, `fig3b-feedback-theta-reduced`, `fig4a-feedforward-gpdm-shapes` and `fig4b-feedback-gpdm-shapes`: theta as 4 to 9 Hz for the peaks and mode shapes, a zero-padded 1024-point transform and normalised power for the filter spectra, and filters not scaled before the decomposition for the modes. Both verification rounds agreed with all 31 outcomes, no outcome changed, and there was no third round. It pins version 21633, the only version listed. The paper, Sandler et al., "Cannabinoids disrupt memory encoding by functionally isolating hippocampal CA1 from CA3" (PLoS Computational Biology, 10.1371/journal.pcbi.1005624), records CA3 and CA1 neurons in six rats performing a delayed-nonmatch-to-sample task with and without THC, fits models with feedforward filters from CA3 to CA1 and feedback filters of each CA1 neuron's own past, reduces the filters to global principal dynamic modes (gPDMs), and reports that THC lowers performance, theta power and the number of connected CA3 and CA1 pairs, and that changes in the filters go with the behavioural deficit. The claims were written from the version of record and its supplementary methods without the figures; the paper links no code. Only claims on the deposited filters could be tested, so the estimation of the filters from spikes is not, and every claim on behaviour, firing rates, sample-presentation cells, spike train theta, the share of significant models, connected pairs or correlation with behaviour is blocked. The seven tested claims depend on `mvar-significant-models`, which is blocked because the 1068 models and the 66% cannot be checked, though its counts of 2139 feedforward and 707 feedback filters match exactly. THC leaves feedforward theta power (P = 0.34) and the feedforward excitatory index (P = 0.24) unchanged, as in the paper. The first feedforward mode has 95.2% of its energy in the first 4 ms bin, the second peaks at 7.81 Hz and the third begins with an inhibitory phase, though its first bin is slightly positive, which read strictly would make the claim partial; the third feedback mode has its trough at 7.81 Hz against 8 Hz. Feedback theta power is 13.1% lower under THC (P = 0.022) against 20.8% (P < .001). That outcome depends on the spectrum, which the paper does not describe: 75 and 128 points give 19.8% and 19.6%, which would be reproduced, and unnormalised power does not differ (P = 0.96), which would be not reproduced. The feedback excitatory index rises by 0.41 percentage points (P = 0.043) against 3.5%, and P is 0.065 or more if filters near each other in the file may be related. The average feedback spectra peak at 8.06 and 8.54 Hz, but the feedforward peak is weak in control and absent under THC, and with theta as 4 to 7 Hz the claim would be not reproduced. Round 1 found that the notebook did not state how far the feedback theta outcome depends on the transform, that the peaks seen with each filter's mean removed are artefacts, that the reading used for the third feedforward mode was not named, and that a test of mode strengths that could be run was left out; in reply every length from 75 to 256 points was run, which showed the match to be an effect of the frequency grid, decays without oscillation were added as a check, both readings were printed, and the strengths of all six modes were compared. Round 2 found sentences the outputs did not support, among them one that treated feedback filters as clearly related to their neighbours, which were corrected. The author's work took about 10 minutes, and the notebook ran in 13 s at first and 20 s at the end. The first verifier handover left one conclusion and the summary in and was rebuilt, and the registry's plain check failed on the `/tmp/dryad` path until the helper module was rewritten in the first revision.

The dataset holds only the estimated filters and modes: the spike trains, the event times and behaviour of the task, and the models that were not significant are absent, while the paper's data statement says that all data are on Dryad, which blocks 22 of 31 claims (major). No filter has a label for its animal, session, CA1 neuron, CA3 neuron or model, so session averages cannot be formed and a model's feedforward and feedback filters cannot be put together (major); neighbouring feedforward filters are more alike than in a shuffled order (mean cosine 0.247 against 0.153 in control, 0.216 against 0.136 under THC), but the README does not say what the order is. The columns of `feedforward_PDMs` and `feedback_PDMs` are in reverse order, column 3 being the first gPDM of Figure 4, and the README does not say so (minor). The deposited gPDMs equal the singular vectors of the THC filters alone, to numerical precision, where the paper says that one set was estimated from all control and THC filters; the modes of all filters differ little from them (cosines 0.979 to 1.000 feedforward, 0.997 to 0.998 feedback) (minor). The paper does not give the number of Laguerre functions, which the deposited filters show was six, or say whether filters were scaled before the decomposition, which the deposited modes show they were not. Four questions are put to the paper's authors: how the filter spectra were computed, normalised and averaged, how the 3.5% rise in the feedback excitatory index was computed, by what rule three gPDMs were found sufficient, and whether the gPDMs of Figure 4 and the strengths correlated with behaviour were taken from THC filters only.

The author's points on the protocol: `docs/archives/dryad.md` tells notebooks to read `/tmp/dryad`, but `tools/entry.py` rejects any `/tmp` path; the protocol blocks any claim that depends on a blocked one, and seven that depend on `mvar-significant-models` were tested because their filters are deposited; it has no outcome for a claim with some numbers that match and others that cannot be checked; it does not cover datasets that hold results in place of recordings, which was recorded as a deviation on each tested claim; the claims file does not list the filter spectrum method as open though it changes an outcome, and it was handled under step 1.6; `dryad.md` asks in one line for SHA-256 where Dryad lists only MD5 here; and the handover removes only cells that begin with "\*\*Result:" or "## Summary", which the protocol does not say.

`summaries/sandler-2017-01.md`:

Most of the paper's main findings, that THC impairs memory performance, weakens theta firing in CA3 and CA1 and reduces CA3 to CA1 connections, could not be tested, because the dataset holds fitted model filters but no spike trains or behavior. In those filters, THC left feedforward theta power unchanged, and the main feedforward and feedback modes had the shapes the paper describes. THC's reduction of feedback theta power held in direction but was smaller, 13.1% against 20.8%, and its size depends on a spectrum method the paper does not describe. The rise in feedback excitation was also much smaller than reported. The links between filter changes and memory deficits could not be tested.

## End of run

11 turns, 1 minutes, $0.96 at API prices, result: success.
