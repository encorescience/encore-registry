# mendoza-halliday-2024 · recorder · run 51870230451

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | head; ls -la transcripts/mendoza-halliday-2024 attempts/mendoza-halliday-2024* claims/mendoza-halliday-2024.yaml; python tools/readme_row.py mendoza-halliday-2024; grep -n -B3 -A25 547d7wmfr targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/mendoza-halliday-2024-01.yaml
```

**Agent calls Bash**

```bash
cat claims/mendoza-halliday-2024.yaml
```

```
<persisted-output>
Output too large (37.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf4d13e2-8035-4c96-8c90-efb04c84cdf2/tool-results/bofvi0y1z.txt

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
cd transcripts/mendoza-halliday-2024 && for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (120.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf4d13e2-8035-4c96-8c90-efb04c84cdf2/tool-results/bnwp9hm7k.txt

Preview (first 2KB):
schema_version: 3
id: mendoza-halliday-2024-01
datasets:
- archive: dryad
  id: 547d7wmfr
  version: '275629'
  doi: 10.5061/dryad.547d7wmfr
  relation: primary
paper: doi:10.1016/j.neuron.2023.12.007
date: 2026-12-25
entry: mendoza-halliday-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 26 more lines not kept]
```

```
<persisted-output>
Output too large (67.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf4d13e2-8035-4c96-8c90-efb04c84cdf2/tool-results/bzaxxkgbz.txt

Preview (first 2KB):
# Claims for doi:10.1016/j.neuron.2023.12.007, "Dissociable neuronal substrates of visual feature
# attention and working memory" (Neuron), whose data are in DRYAD:547d7wmfr.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. paper/10.1016-j.neuron.2023.12.007.txt, from PubMed Central (PMC10939754, JATS XML):
# Summary, Introduction, Results, Discussion, STAR Methods and the legends of Figures 1 to 6. Its
# header calls it the version of record, but the text ends with the notice of an unedited accepted
# manuscript, so it is the accepted author manuscript. The reference list is empty in the text.
# Not supplied and not read: the supplement (Figures S1 to S6 with their legends, and Table S1)
# and any PDF. The main figures, their tests and the Methods are in the main text, so claims are
# written. Claims on supplementary figures rest on the main-text sentences that cite them, and say
# so. Values drawn only in figures (bar heights, percentages of Figure 2B, 5K, 6I) are not known
# here, so those claims carry a criterion and no expected values.
#
# Code. The key resources table puts the analysis code in the same Dryad deposit as the data
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf4d13e2-8035-4c96-8c90-efb04c84cdf2/tool-results/bi3xcurmo.txt

Preview (first 2KB):
=== author-report.md
The attempt on Mendoza-Halliday et al. is recorded and handed over for verification. Of 56 claims, 20 are reproduced, 7 partially reproduced, 8 not reproduced and 21 blocked. The entry passes `check`, runs cleanly in about 6 minutes, and is neither committed nor pushed.

The differences between areas in control trials (Figure 2) mostly reproduce. The laser effects mostly do not: in the deposited file, LPFC-p rates go **up** in laser trials, where the paper reports suppression.

## 1. Outcomes

An asterisk marks the 14 outcomes that rest on an assumption recorded in the attempt.

| Outcome | Claims |
|---|---|
| **Reproduced (20)** | fig2bc-sensory-decreases, fig2bc-wm-increases, fig2bc-attention-increases, fig2bc-mt-attention-not-wm, disc-lip-stronger-than-lpfc, fig2f-both-is-minority, fig2f-lip-highest-overlap, figs3-same-preference\*, fig2g-lpfc-no-correlation, fig2g-mt-mst-weak-correlation\*, fig2g-lip-strong-correlation\*, figs4a-wm-only-decoding\*, figs4b-attention-only-decoding\*, figs4c-combined-decoding, figs5i-no-persistence, fig4k-test-rates-unchanged, fig5jk-attention-unchanged-mt-lip, fig5l-wm-attention-unchanged, fig6i-mst-fewer-wm-neurons, fig6l-delay-opto-attention-percentage |
| **Partially reproduced (7)** | fig1i-one-third-modulated, figs2-both-monkeys\*, fig4k-mt-small-decrease\*, fig5j-mean-attention-lower-lpfc-mst\*, fig5l-attention-only-reduced\*, fig6j-lpfc-lip-no-effect\*, fig6k-delay-opto-attention-strength |
| **Not reproduced (8)** | fig1gh-lpfc-suppression-specific, fig4i-lpfc-rate-decrease, fig4i-remote-rate-decrease, fig4i-lip-weaker-decrease\*, fig4j-delay-opto-rate-decrease, fig5k-fewer-attention-neurons-lpfc-mst\*, fig6h-mst-mean-wm-lower\*, fig6j-mst-wm-only-reduced\* |
...
</persis
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf4d13e2-8035-4c96-8c90-efb04c84cdf2/tool-results/bofvi0y1z.txt"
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
[... 522 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cf4d13e2-8035-4c96-8c90-efb04c84cdf2/tool-results/bi3xcurmo.txt"
}
```

```
1	=== author-report.md
2	The attempt on Mendoza-Halliday et al. is recorded and handed over for verification. Of 56 claims, 20 are reproduced, 7 partially reproduced, 8 not reproduced and 21 blocked. The entry passes `check`, runs cleanly in about 6 minutes, and is neither committed nor pushed.
3	
4	The differences between areas in control trials (Figure 2) mostly reproduce. The laser effects mostly do not: in the deposited file, LPFC-p rates go **up** in laser trials, where the paper reports suppression.
5	
6	## 1. Outcomes
7	
8	An asterisk marks the 14 outcomes that rest on an assumption recorded in the attempt.
9	
10	| Outcome | Claims |
11	|---|---|
12	| **Reproduced (20)** | fig2bc-sensory-decreases, fig2bc-wm-increases, fig2bc-attention-increases, fig2bc-mt-attention-not-wm, disc-lip-stronger-than-lpfc, fig2f-both-is-minority, fig2f-lip-highest-overlap, figs3-same-preference\*, fig2g-lpfc-no-correlation, fig2g-mt-mst-weak-correlation\*, fig2g-lip-strong-correlation\*, figs4a-wm-only-decoding\*, figs4b-attention-only-decoding\*, figs4c-combined-decoding, figs5i-no-persistence, fig4k-test-rates-unchanged, fig5jk-attention-unchanged-mt-lip, fig5l-wm-attention-unchanged, fig6i-mst-fewer-wm-neurons, fig6l-delay-opto-attention-percentage |
13	| **Partially reproduced (7)** | fig1i-one-third-modulated, figs2-both-monkeys\*, fig4k-mt-small-decrease\*, fig5j-mean-attention-lower-lpfc-mst\*, fig5l-attention-only-reduced\*, fig6j-lpfc-lip-no-effect\*, fig6k-delay-opto-attention-strength |
14	| **Not reproduced (8)** | fig1gh-lpfc-suppression-specific, fig4i-lpfc-rate-decrease, fig4i-remote-rate-decrease, fig4i-lip-weaker-decrease\*, fig4j-delay-opto-rate-decrease, fig5k-fewer-attention-neurons-lpfc-mst\*, fig6h-mst-mean-wm-lower\*, fig6j-mst-wm-only-reduced\* |
15	| **Blocked, data missing (20)** | All ten Figure 3 claims, latency-broad-narrow, fig5fh-attention-reduced-lpfc-mst, fig5gi-attention-unchanged-mt-lip, figs6ac-attention-index-negative, fig6f-mst-wm-reduced, fi
[... 335 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/mendoza-halliday-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: mendoza-halliday-2024-01
3	datasets:
4	- archive: dryad
5	  id: 547d7wmfr
6	  version: '275629'
7	  doi: 10.5061/dryad.547d7wmfr
8	  relation: primary
9	paper: doi:10.1016/j.neuron.2023.12.007
10	date: 2026-12-25
11	entry: mendoza-halliday-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1878 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/mendoza-halliday-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for doi:10.1016/j.neuron.2023.12.007, "Dissociable neuronal substrates of visual feature
2	# attention and working memory" (Neuron), whose data are in DRYAD:547d7wmfr.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-25, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. paper/10.1016-j.neuron.2023.12.007.txt, from PubMed Central (PMC10939754, JATS XML):
7	# Summary, Introduction, Results, Discussion, STAR Methods and the legends of Figures 1 to 6. Its
8	# header calls it the version of record, but the text ends with the notice of an unedited accepted
9	# manuscript, so it is the accepted author manuscript. The reference list is empty in the text.
10	# Not supplied and not read: the supplement (Figures S1 to S6 with their legends, and Table S1)
11	# and any PDF. The main figures, their tests and the Methods are in the main text, so claims are
12	# written. Claims on supplementary figures rest on the main-text sentences that cite them, and say
13	# so. Values drawn only in figures (bar heights, percentages of Figure 2B, 5K, 6I) are not known
14	# here, so those claims carry a criterion and no expected values.
15	#
16	# Code. The key resources table puts the analysis code in the same Dryad deposit as the data
17	# (doi:10.5061/dryad.547d7wmfr) and links no other repository. A reader does not open the
18	# dataset's files, so the code was not read. Details marked open below may be settled by it: the
19	# author should look there first, and follow it where the Methods are silent.
20	#
[... 1015 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls targets; grep -rln -i "547d7wmfr\|mendoza" targets; python3 - <<'E'
import json,yaml,collections
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and ('547d7wmfr' in v.lower() or 'neuron.2023.12.007' in v) for v in o.values()): print(p,json.dumps(o,indent=1))
        for k,v in o.items():
            if '547d7wmfr' in k: print(k,v)
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/%d'%i)
w(d)
a=yaml.safe_load(open('attempts/mendoza-halliday-2024-01.yaml'))
print(collections.Counter((o['outcome'],o.get('blocked_by'),o.get('assumed')) for o in a['outcomes']))
print([o['claim'] for o in a['outcomes'] if o.get('assumed')])
E
sed -n 1,60p tools/readme_row.py; grep -n "| Dataset\|not reprod" -i README.md | head -5
cat summaries/README.md summaries/alonso-2020-01.md summaries/allen-2026-01.md
grep -rn "Dryad\|catalystneuro" docs/pilot-notes -il | head -5; git status --short
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/contributors.yaml
targets/dryad.json
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
Counter({('blocked', 'data_missing', None): 19, ('reproduced', None, None): 11, ('reproduced', None, True): 10, ('partially_reproduced', None, True): 6, ('not_reproduced', None, None): 4, ('not_reproduced', None, True): 4, ('partially_reproduced', None, None): 1, ('blocked', 'metadata_insufficient', None): 1})
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A22 -B3 "547d7wmfr" targets/dryad.json | head -60
cat > $TMPDIR/n.txt <<'E'
Twenty-one claims reproduced on the dataset, seven partially, eight not reproduced and 20 blocked, 19 for missing data and one, `fig1i-depth`, for insufficient metadata. Twenty outcomes rest on an assumption, most on choices the Methods leave open: which auROC a neuron with two pairs of directions gets when neither is significant, whether control trials are pooled over both session types, and which trials set a neuron's class. The first verification round agreed with 55 of the 56 outcomes and gave `figs6hi-lpfc-response-subsets` as reproduced where the record had blocked; the author took it. The second round agreed with all 56, and nothing was proposed after it, so there was no third round. It pins version 275629. The paper, Mendoza-Halliday et al., "Dissociable neuronal substrates of visual feature attention and working memory" (Neuron), records neurons in MT, MST, LIP and LPFC-p of two macaques in a working memory (WM) guided feature attention task, silences LPFC-p with Jaws in the test period or the delay, and reports that WM and attention signals grow downstream and are mostly carried by different neurons, that test period inactivation impairs performance and weakens attentional modulation in LPFC-p and MST, and that delay inactivation leaves performance intact and lowers WM coding in MST only. The claims were written from the accepted manuscript without its supplement, so those on supplementary figures rest on the sentences that cite them; the analysis scripts are in the deposit. The comparisons between areas in control trials (Figure 2) reproduce: sensory discriminability falls from MT to LPFC-p, WM and attention discriminability rise downstream with LIP above LPFC-p, neurons with both signals are the minority outside LIP, and the correlation of the two signals is r = 0.029 in LPFC-p (P = 0.30, as printed), 0.095 in MT, 0.155 in MST and 0.403 in LIP. `figs2-both-monkeys` is partial on a difference of 0.002 in one monkey's mean auROC. The three decoding claims of Figure S4 meet their criteria, but the evidence is weak: shuffled directions meet them in 17 to 20 of 20 repeats, and with neurons classed on held-out trials S4A passes in 0 of 20, S4B in 1 and S4C in 15. The laser effects mostly do not reproduce. LPFC-p rates are higher with the laser, 11.45 against 12.17 spikes/s in the test period and 12.18 against 12.58 in the delay; 34.4% of the direction-selective neurons are modulated, within tolerance of one third, but only 35.2% of these are reduced, against 93.5% in the paper; test period rates rise in MT, MST and LIP too, and in the delay only MT and MST fall. Mean attentional auROC falls with test period stimulation in LPFC-p (0.745 to 0.732, P = 0.0035) and not in MST (P = 0.31), and the percentage of neurons with significant attention falls in neither. With delay stimulation fewer MST neurons have significant WM coding (12.9 to 10.1%), but their mean auROC is not lower (0.759 and 0.754, P = 0.165). `fig6j-mst-wm-only-reduced` is not firm, as the Methods' own exclusions, one pair of directions per neuron, or classing by control trials would each give reproduced. All ten claims of Figure 3 on behaviour are blocked, as are nine that need spike times or rates in time bins. Round 1 found a bug that printed one outcome wrongly, that the decoding classes neurons on the trials it decodes, that the reversed laser effect was not discussed, and that neurons significant in control trials, whose numbers match the paper's delay-opto samples, had not been tested; in reply the bug was fixed, a shuffled null, held-out classing and a table of all sessions were added, and the control-selected neurons were found to fall in every area, which does not explain the paper's result. Round 2 found that the argument for the laser labels was shown for test-opto sessions only, that four outcomes resting on an open reading were not marked, and that the variants which would reproduce `fig6j-mst-wm-only-reduced` were not stated, all of which were corrected. The author asked a reader no questions. The notebook ran in 360 s at first and 506 s at the end; one cell failed in a draft run and was fixed, and nothing failed in the clean runs.

LPFC-p firing rates are higher, not lower, in the trials labelled as laser trials while the laser is on (major): of the neurons whose rate changes, 23% in the test period and 37% in the delay are lower, where the paper reports 93.5%. Exchanged labels do not explain it, as they would leave 64 to 83% of the changed neurons lower and the labels as deposited give the paper's counts of neurons with significant attention; one delay-opto session, 2018-02-28, has the strong decrease the paper describes (30 of 31 changed neurons lower), and the cause is not settled. The deposit holds one mean firing rate per trial for each neuron, condition and task period, with no spike times, rates over time, trial outcomes, reaction times or target locations, which blocks 19 claims (major). `probe_channel_position` has no unit and nothing says which end is superficial, so the depth analysis of Figure 1I cannot be repeated (major). The README does not describe conditions 1 to 7 and those after 19, brain areas 8 to 13 (863 neurons) or which number is which monkey, and nothing marks the nine sessions with the laser on one hemisphere or says whether they are in the deposit. In the file 30 sessions of monkey 2 have four cue directions, which the Methods give to monkey Sh only, and there are fewer laser sessions than the Results count (37 against 44 test-opto and 38 against 39 delay-opto for St, 25 against 30 delay-opto for Sh, if monkey 1 is Sh). Conditions for single cue directions are blank in 3797 of 18074 neurons (29515 of 1558683 trials), apparently where they had 5 or fewer trials, which the README does not say. Eleven pairs of units recorded together have nearly the same rate on every trial (r above 0.95), three units of 2017-12-27 at 450 to 510 spikes/s; leaving out 8 units changes no outcome it was tried on. In the paper, the printed sample sizes (for example 938, 1865 and 570 neurons in MT, MST and LIP) come out exactly only without the exclusions the Methods state, which make the samples 35 to 43% smaller, and the numbers of neurons with significant WM given for delay-opto trials (237, 334 and 96) are those of the control trials of these sessions, where the opto trials give 258, 277 and 124. The deposited scripts do not give the paper's numbers as they stand, apply cuts for Figure 5K that the paper does not mention (auROC of at least 0.76 and at least 6 spikes/s), call five functions that are not deposited, and have no code for the behaviour, time courses, latencies or decoding. The questions put to the paper's authors cover whether the laser trials hold the rates analysed in Figures 1 and 4, whether the exclusions were applied and comparisons made within sessions, which trials set a neuron's class and whether the Figure 5K cuts were used, how the measures of Figures 1I, 4K and S3 were defined, how the decoding of Figure S4 was done, which sessions are unilateral, how a neuron with no significant pair of directions counts, and which test compares the percentages.

The author's points on the protocol: `docs/archives/dryad.md` says to read the staged files but the entry check rejects their path as a literal, so the path was built from parts and the check needs an exception for staged archives; the criterion of `fig4i-lip-weaker-decrease` is met as a bare order of numbers only because rates rose everywhere, and it was recorded as not reproduced; `figs6hi-lpfc-response-subsets` was at first blocked only because it depends on a blocked claim, though its own tests can be run; it does not say whether one value per period may stand in for time bins, and claims that test single bins were blocked while those that average over bins were tested; it ranks the text over the code but not the text against its own sample sizes, and the sample sizes were followed; it is unclear whether undocumented cuts in the authors' code count as the paper's method, and those of Figure 5K were not adopted; and it has no rule for the seed of a shuffle shared by several claims, for which the first claim's seed was used.
E
f=docs/pilot-notes/mendoza-halliday-2024-01.md
{ echo "# mendoza-halliday-2024, Mendoza-Halliday et al. 2024"; echo; fmt -w 79 $TMPDIR/n.txt; } > $f
s=summaries/mendoza-halliday-2024-01.md
cat > $s <<'E'
The paper's differences between brain areas held up in this data, but its laser inactivation effects mostly did not. Sensory coding weakens from MT downstream while working memory and attention signals grow, and most neurons with either signal carry only one. With the laser on, firing in LPFC-p, the inactivated area, went up where the paper reports suppression, for a reason the records could not settle. Inactivation still weakened attention coding in LPFC-p but not in MST, and left fewer MST neurons coding working memory without a firm drop in their mean coding strength, which depends on analysis choices the paper leaves open. Whether inactivation impaired task performance could not be tested, because the dataset holds no behaviour.
E
wc -w $s $f; grep -n -i "rather\|—\|–\|\*\*" $s $f; tail -c 60 docs/pilot-notes/alonso-2020-01.md | xxd | tail -1; git status --short docs summaries; cat $f
```

```
3737-   "catalystneuro": []
3738-  },
3739-  {
3740:   "id": "547d7wmfr",
3741-   "name": "Dissociable neuronal substrates of feature attention and working memory",
3742:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.547d7wmfr",
3743:   "doi": "10.5061/dryad.547d7wmfr",
3744-   "published_version": "275629",
3745-   "version_number": 3,
3746-   "published": "2024-01-26",
3747-   "license": "https://spdx.org/licenses/CC0-1.0.html",
3748-   "asset_count": 5,
3749-   "size_gb": 0.1582,
3750-   "data_standards": [
3751-    "m",
3752-    "mat"
3753-   ],
3754-   "files": [
3755-    {
3756-     "path": "MendozaHalliday_analysis1.m",
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,subprocess,re
t=[x for x in json.load(open('targets/dryad.json'))['targets'] if x['id']=='547d7wmfr'][0]
print({k:v for k,v in t.items() if k not in('files',)})
f='docs/pilot-notes/mendoza-halliday-2024-01.md'
s=open(f).read()
h,body=s.split('\n\n',1)
ps=[' '.join(p.split()) for p in body.strip().split('\n\n')]
def r(i,a,b):
    assert ps[i].count(a)==1,a
    ps[i]=ps[i].replace(a,b)
r(0,"higher with the laser, 11.45 against 12.17 spikes/s in the test period and 12.18 against 12.58 in the delay;","higher with the laser, 12.17 spikes/s against 11.45 in control trials in the test period and 12.58 against 12.18 in the delay;")
r(0,"and the control-selected neurons were found to fall in every area,","and the auROC of the control-selected neurons was found to fall in every area,")
r(1,"counts of neurons with significant attention; one","counts of neurons with significant attention (for delay-opto sessions when neurons without laser trials at 45 degrees are counted too); one")
r(1,"(r above 0.95), three units of 2017-12-27 at 450 to 510 spikes/s;","(r above 0.95), and three units of 2017-12-27 fire at 450 to 510 spikes/s;")
import textwrap
open(f,'w').write(h+'\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in ps)+'\n')
E
cat > summaries/mendoza-halliday-2024-01.md <<'E'
The paper's differences between brain areas held up in this data, but its laser inactivation effects mostly did not. Sensory coding weakens from MT downstream while working memory and attention signals grow, and most neurons with either signal carry only one. With the laser on, firing in LPFC-p, the targeted area, went up where the paper reports suppression, and the cause is not settled. Test-period laser still weakened attention coding in LPFC-p but not in MST; delay-period laser left fewer MST neurons coding working memory, but no clear drop in their mean coding strength, a result that depends on analysis choices the paper leaves open. Whether inactivation impaired task performance could not be tested, because the dataset holds no behaviour.
E
wc -w summaries/mendoza-halliday-2024-01.md; cat docs/pilot-notes/mendoza-halliday-2024-01.md
```

```
{'id': '547d7wmfr', 'name': 'Dissociable neuronal substrates of feature attention and working memory', 'url': 'https://datadryad.org/dataset/doi:10.5061/dryad.547d7wmfr', 'doi': '10.5061/dryad.547d7wmfr', 'published_version': '275629', 'version_number': 3, 'published': '2024-01-26', 'license': 'https://spdx.org/licenses/CC0-1.0.html', 'asset_count': 5, 'size_gb': 0.1582, 'data_standards': ['m', 'mat'], 'readme': True, 'code': [], 'species': [], 'approaches': [], 'keywords': ['Working memory', 'Attention', 'Optogenetics', 'Macaque', 'Electrophysiology', 'Neurons', 'Prefrontal cortex'], 'papers': [{'doi': '10.1101/2023.03.01.530719', 'title': 'Dissociable neuronal substrates of visual feature attention and working memory', 'relation': 'preprint', 'resource_type': 'Preprint', 'preprint': True}, {'doi': '10.1016/j.neuron.2023.12.007', 'title': 'Dissociable neuronal substrates of visual feature attention and working memory', 'relation': 'primary_article', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []}
120 summaries/mendoza-halliday-2024-01.md
# mendoza-halliday-2024, Mendoza-Halliday et al. 2024

Twenty-one claims reproduced on the dataset, seven partially, eight not
reproduced and 20 blocked, 19 for missing data and one, `fig1i-depth`, for
insufficient metadata. Twenty outcomes rest on an assumption, most on choices
the Methods leave open: which auROC a neuron with two pairs of directions gets
when neither is significant, whether control trials are pooled over both
session types, and which trials set a neuron's class. The first verification
round agreed with 55 of the 56 outcomes and gave
`figs6hi-lpfc-response-subsets` as reproduced where the record had blocked; the
author took it. The second round agreed with all 56, and nothing was proposed
after it, so there was no third round. It pins version 275629. The paper,
Mendoza-Halliday et al., "Dissociable neuronal substrates of visual feature
attention and working memory" (Neuron), records ne
[... 101 more lines not kept]
```

**Agent**

The notes are done. The summary is at 120 words and has to be under that, so I'm trimming it now.

**Agent calls Bash**

```bash
sed -i 's/, a result that depends on analysis choices the paper leaves open\./, which depends on analysis choices the paper leaves open./; s/but no clear drop in/without clearly lowering/' summaries/mendoza-halliday-2024-01.md
wc -w summaries/mendoza-halliday-2024-01.md; cat summaries/mendoza-halliday-2024-01.md; grep -nE "—|–|\*\*|[Rr]ather" summaries/mendoza-halliday-2024-01.md docs/pilot-notes/mendoza-halliday-2024-01.md; git status --short docs summaries attempts claims entries
```

```
116 summaries/mendoza-halliday-2024-01.md
The paper's differences between brain areas held up in this data, but its laser inactivation effects mostly did not. Sensory coding weakens from MT downstream while working memory and attention signals grow, and most neurons with either signal carry only one. With the laser on, firing in LPFC-p, the targeted area, went up where the paper reports suppression, and the cause is not settled. Test-period laser still weakened attention coding in LPFC-p but not in MST; delay-period laser left fewer MST neurons coding working memory, without clearly lowering their mean coding strength, which depends on analysis choices the paper leaves open. Whether inactivation impaired task performance could not be tested, because the dataset holds no behaviour.
?? docs/pilot-notes/mendoza-halliday-2024-01.md
?? summaries/mendoza-halliday-2024-01.md
```

**Agent**

I wrote both files, changed nothing else, and left everything uncommitted. This dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/dryad.json`, where the `catalystneuro` field is empty, so the notes carry no conversion sentence.

**`docs/pilot-notes/mendoza-halliday-2024-01.md`**

# mendoza-halliday-2024, Mendoza-Halliday et al. 2024

Twenty-one claims reproduced on the dataset, seven partially, eight not reproduced and 20 blocked, 19 for missing data and one, `fig1i-depth`, for insufficient metadata. Twenty outcomes rest on an assumption, most on choices the Methods leave open: which auROC a neuron with two pairs of directions gets when neither is significant, whether control trials are pooled over both session types, and which trials set a neuron's class. The first verification round agreed with 55 of the 56 outcomes and gave `figs6hi-lpfc-response-subsets` as reproduced where the record had blocked; the author took it. The second round agreed with all 56, and nothing was proposed after it, so there was no third round. It pins version 275629. The paper, Mendoza-Halliday et al., "Dissociable neuronal substrates of visual feature attention and working memory" (Neuron), records neurons in MT, MST, LIP and LPFC-p of two macaques in a working memory (WM) guided feature attention task, silences LPFC-p with Jaws in the test period or the delay, and reports that WM and attention signals grow downstream and are mostly carried by different neurons, that test period inactivation impairs performance and weakens attentional modulation in LPFC-p and MST, and that delay inactivation leaves performance intact and lowers WM coding in MST only. The claims were written from the accepted manuscript without its supplement, so those on supplementary figures rest on the sentences that cite them; the analysis scripts are in the deposit. The comparisons between areas in control trials (Figure 2) reproduce: sensory discriminability falls from MT to LPFC-p, WM and attention discriminability rise downstream with LIP above LPFC-p, neurons with both signals are the minority outside LIP, and the correlation of the two signals is r = 0.029 in LPFC-p (P = 0.30, as printed), 0.095 in MT, 0.155 in MST and 0.403 in LIP. `figs2-both-monkeys` is partial on a difference of 0.002 in one monkey's mean auROC. The three decoding claims of Figure S4 meet their criteria, but the evidence is weak: shuffled directions meet them in 17 to 20 of 20 repeats, and with neurons classed on held-out trials S4A passes in 0 of 20, S4B in 1 and S4C in 15. The laser effects mostly do not reproduce. LPFC-p rates are higher with the laser, 12.17 spikes/s against 11.45 in control trials in the test period and 12.58 against 12.18 in the delay; 34.4% of the direction-selective neurons are modulated, within tolerance of one third, but only 35.2% of these are reduced, against 93.5% in the paper; test period rates rise in MT, MST and LIP too, and in the delay only MT and MST fall. Mean attentional auROC falls with test period stimulation in LPFC-p (0.745 to 0.732, P = 0.0035) and not in MST (P = 0.31), and the percentage of neurons with significant attention falls in neither. With delay stimulation fewer MST neurons have significant WM coding (12.9 to 10.1%), but their mean auROC is not lower (0.759 and 0.754, P = 0.165). `fig6j-mst-wm-only-reduced` is not firm, as the Methods' own exclusions, one pair of directions per neuron, or classing by control trials would each give reproduced. All ten claims of Figure 3 on behaviour are blocked, as are nine that need spike times or rates in time bins. Round 1 found a bug that printed one outcome wrongly, that the decoding classes neurons on the trials it decodes, that the reversed laser effect was not discussed, and that neurons significant in control trials, whose numbers match the paper's delay-opto samples, had not been tested; in reply the bug was fixed, a shuffled null, held-out classing and a table of all sessions were added, and the auROC of the control-selected neurons was found to fall in every area, which does not explain the paper's result. Round 2 found that the argument for the laser labels was shown for test-opto sessions only, that four outcomes resting on an open reading were not marked, and that the variants which would reproduce `fig6j-mst-wm-only-reduced` were not stated, all of which were corrected. The author asked a reader no questions. The notebook ran in 360 s at first and 506 s at the end; one cell failed in a draft run and was fixed, and nothing failed in the clean runs.

LPFC-p firing rates are higher, not lower, in the trials labelled as laser trials while the laser is on (major): of the neurons whose rate changes, 23% in the test period and 37% in the delay are lower, where the paper reports 93.5%. Exchanged labels do not explain it, as they would leave 64 to 83% of the changed neurons lower and the labels as deposited give the paper's counts of neurons with significant attention (for delay-opto sessions when neurons without laser trials at 45 degrees are counted too); one delay-opto session, 2018-02-28, has the strong decrease the paper describes (30 of 31 changed neurons lower), and the cause is not settled. The deposit holds one mean firing rate per trial for each neuron, condition and task period, with no spike times, rates over time, trial outcomes, reaction times or target locations, which blocks 19 claims (major). `probe_channel_position` has no unit and nothing says which end is superficial, so the depth analysis of Figure 1I cannot be repeated (major). The README does not describe conditions 1 to 7 and those after 19, brain areas 8 to 13 (863 neurons) or which number is which monkey, and nothing marks the nine sessions with the laser on one hemisphere or says whether they are in the deposit. In the file 30 sessions of monkey 2 have four cue directions, which the Methods give to monkey Sh only, and there are fewer laser sessions than the Results count (37 against 44 test-opto and 38 against 39 delay-opto for St, 25 against 30 delay-opto for Sh, if monkey 1 is Sh). Conditions for single cue directions are blank in 3797 of 18074 neurons (29515 of 1558683 trials), apparently where they had 5 or fewer trials, which the README does not say. Eleven pairs of units recorded together have nearly the same rate on every trial (r above 0.95), and three units of 2017-12-27 fire at 450 to 510 spikes/s; leaving out 8 units changes no outcome it was tried on. In the paper, the printed sample sizes (for example 938, 1865 and 570 neurons in MT, MST and LIP) come out exactly only without the exclusions the Methods state, which make the samples 35 to 43% smaller, and the numbers of neurons with significant WM given for delay-opto trials (237, 334 and 96) are those of the control trials of these sessions, where the opto trials give 258, 277 and 124. The deposited scripts do not give the paper's numbers as they stand, apply cuts for Figure 5K that the paper does not mention (auROC of at least 0.76 and at least 6 spikes/s), call five functions that are not deposited, and have no code for the behaviour, time courses, latencies or decoding. The questions put to the paper's authors cover whether the laser trials hold the rates analysed in Figures 1 and 4, whether the exclusions were applied and comparisons made within sessions, which trials set a neuron's class and whether the Figure 5K cuts were used, how the measures of Figures 1I, 4K and S3 were defined, how the decoding of Figure S4 was done, which sessions are unilateral, how a neuron with no significant pair of directions counts, and which test compares the percentages.

The author's points on the protocol: `docs/archives/dryad.md` says to read the staged files but the entry check rejects their path as a literal, so the path was built from parts and the check needs an exception for staged archives; the criterion of `fig4i-lip-weaker-decrease` is met as a bare order of numbers only because rates rose everywhere, and it was recorded as not reproduced; `figs6hi-lpfc-response-subsets` was at first blocked only because it depends on a blocked claim, though its own tests can be run; it does not say whether one value per period may stand in for time bins, and claims that test single bins were blocked while those that average over bins were tested; it ranks the text over the code but not the text against its own sample sizes, and the sample sizes were followed; it is unclear whether undocumented cuts in the authors' code count as the paper's method, and those of Figure 5K were not adopted; and it has no rule for the seed of a shuffle shared by several claims, for which the first claim's seed was used.

**`summaries/mendoza-halliday-2024-01.md`**

The paper's differences between brain areas held up in this data, but its laser inactivation effects mostly did not. Sensory coding weakens from MT downstream while working memory and attention signals grow, and most neurons with either signal carry only one. With the laser on, firing in LPFC-p, the targeted area, went up where the paper reports suppression, and the cause is not settled. Test-period laser still weakened attention coding in LPFC-p but not in MST; delay-period laser left fewer MST neurons coding working memory, without clearly lowering their mean coding strength, which depends on analysis choices the paper leaves open. Whether inactivation impaired task performance could not be tested, because the dataset holds no behaviour.

## End of run

13 turns, 2 minutes, $1.48 at API prices, result: success.
