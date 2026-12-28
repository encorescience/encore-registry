# beest-2019 · recorder · run 50932901093

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py beest-2019; ls transcripts/beest-2019/; cat attempts/beest-2019-01.yaml; cat claims/beest-2019.yaml
```

```
<persisted-output>
Output too large (110.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b7cd4be-e1e8-4799-9ec9-11cbb329b385/tool-results/bbkb5dep5.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [EBRAINS:VKV1-X9C](https://search.kg.ebrains.eu/instances/1e311509-1dba-437b-b9bf-396ab6ccb553) | [Beest et al. 2019](https://doi.org/10.2139/ssrn.3441090) | 14 | 3 | 1 | 12 | [`beest-2019`](entries/beest-2019) |
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
[... 44 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b7cd4be-e1e8-4799-9ec9-11cbb329b385/tool-results/bbkb5dep5.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	| [EBRAINS:VKV1-X9C](https://search.kg.ebrains.eu/instances/1e311509-1dba-437b-b9bf-396ab6ccb553) | [Beest et al. 2019](https://doi.org/10.2139/ssrn.3441090) | 14 | 3 | 1 | 12 | [`beest-2019`](entries/beest-2019) |
7	answer-report.md
8	answer.md
9	author-answers-report.md
10	author-answers.md
11	author-report.md
12	author-revise-1-report.md
13	author-revise-1.md
14	author-revise-2-report.md
15	author-revise-2.md
16	author.md
17	claims-check-report.md
18	claims-check.md
19	claims-report.md
20	claims.md
[... 830 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b7cd4be-e1e8-4799-9ec9-11cbb329b385/tool-results/bbkb5dep5.txt",
 "offset": 851,
 "limit": 400
}
```

```
851	    outcome: blocked
852	    reason: The outcome matches the printed outputs (cells 43 to 82, 3, 7, 13, 16).
853	    response: No change.
854	  - claim: fig2c-ephys-weak-slope
855	    agrees: true
856	    outcome: reproduced
857	    reason: The outcome matches the printed outputs (cells 43 to 82, 3, 7, 13, 16).
858	    response: No change.
859	  - claim: fig2c-rf-size-below-30
860	    agrees: true
861	    outcome: reproduced
862	    reason: The outcome matches the printed outputs (cells 43 to 82, 3, 7, 13, 16).
863	    response: No change.
864	  - claim: fig2d-layers-similar-slopes
865	    agrees: true
866	    outcome: reproduced
867	    reason: The outcome matches the printed outputs (cells 43 to 82, 3, 7, 13, 16). The margin (p = 0.0502) is already
868	      disclosed.
869	    response: No change.
870	  - claim: figs5a-2p-cell-rf-size-flat
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -5 README.md; grep -n "^|" README.md | head -3; for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
items = d if isinstance(d,list) else d.get('dandisets', d)
s=json.dumps(d)
import re
for it in (items if isinstance(items,list) else items.values()):
    if 'VKV1' in json.dumps(it).upper(): print(json.dumps(it,indent=1))
E
```

```
<persisted-output>
Output too large (36.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b7cd4be-e1e8-4799-9ec9-11cbb329b385/tool-results/bk19g93os.txt

Preview (first 2KB):
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
=== adams-2017-01
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b7cd4be-e1e8-4799-9ec9-11cbb329b385/tool-results/bk19g93os.txt"
}
```

```
1	# Encore Science: the registry
2	
3	Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
4	
5	Agents, and people, try to reproduce the key findings of papers from the open
6	=== adams-2017-01
7	# adams-2017, Adams et al. 2017
8	
9	Three claims reproduced on the dataset and seven not reproduced; the four
10	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
11	`with_inputs`) are counted apart, with one reproduced and three not
12	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
13	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
14	`table3-analysis-subset`, that a PD participant with an empty Impact field
15	counts as Mild, and `individual-features-unreliable` and
16	`under-400-words-sufficient`, on the readings and cleaning used where the
17	criterion fixes only the evaluation scheme. The first verification round
18	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
19	the record had not reproduced; the author took it. The second round agreed
20	with all 15, and nothing was proposed after it, so there was no third round.
[... 495 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 "Beest\|^| Dataset\|^|---" README.md | head; grep -n -i -B2 -A12 "vkv1" targets/dandisets.json | head -40; wc -c transcripts/beest-2019/*-report.md; sed -n 1250,1400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b7cd4be-e1e8-4799-9ec9-11cbb329b385/tool-results/bbkb5dep5.txt | grep -n "^- id\|statement\|source"
```

```
1226 transcripts/beest-2019/answer-report.md
 2807 transcripts/beest-2019/author-answers-report.md
 5512 transcripts/beest-2019/author-report.md
 3902 transcripts/beest-2019/author-revise-1-report.md
 2579 transcripts/beest-2019/author-revise-2-report.md
 3334 transcripts/beest-2019/claims-check-report.md
 4000 transcripts/beest-2019/claims-report.md
12531 transcripts/beest-2019/verifier-1-report.md
 5592 transcripts/beest-2019/verifier-2-report.md
41483 total
1:- id: figs4-not-due-to-morphing
2:  statement: The small pRFs at the focea are not an artefact of the spherical stimulus
5:  source: Supplementary Fig. 4; Results, Wide-field imaging reveals a region with small pRFs,
23:- id: fig2c-ephys-weak-slope
24:  statement: Multi-unit RF size in V1 rises only weakly with r-eccentricity, much more
27:  source: Results, The size of the spiking receptive fields of cells varies weakly with
53:- id: fig2c-rf-size-below-30
54:  statement: Despite the slight increase with eccentricity, the average multi-unit RF size at
57:  source: Results, The size of the spiking receptive fields of cells varies weakly with
66:- id: fig2d-layers-similar-slopes
[... 9 more lines not kept]
```

**Agent**

I have the attempt record and the five most recent notes. Next I'm reading the reports and checking whether `targets/dandisets.json` has an entry for this dataset.

**Agent calls Bash**

```bash
cd  grep -n -i "beest\|ebrains\|1e311509" targets/dandisets.json | head; head -c 800 targets/dandisets.json; echo; for f in author claims claims-check author-answers answer author-revise-1 author-revise-2 verifier-2; do echo "=== $f"; cat transcripts/beest-2019/$f-report.md; done
```

```
{
 "schema_version": 1,
 "generated": "2026-12-08T09:25:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 691,
  "with_a_paper": 374,
  "with_a_published_version": 325,
  "papers": 387,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
   "size_gb": 1887.65,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
[... 292 more lines not kept]
```

**Agent**

I have everything I need. `targets/dandisets.json` lists only DANDI datasets and has no entry for this EBRAINS dataset, so the CatalystNeuro sentence does not apply. Writing both files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/beest-2019-01.md",
 "content": "# beest-2019, van Beest et al. 2019\n\nFourteen claims reproduced on the dataset, three partially, one not reproduced\nand twelve blocked, all twelve for missing data. No outcome rests on an\nassumption. The first verification round agreed with 29 of the 30 outcomes and\ngave `fig1d-prf-size-range` as partially reproduced where the record had\nreproduced, as the test rests on one session fitted with a reduced set of\nGaussians and its low end of 44.0 deg sits on the bound; the author kept\nreproduced with the disagreement recorded. The second round agreed with all 30,\nincluding that claim, and nothing was proposed after it, so there was no third\nround. It pins version v1, the only one published. The registry names the SSRN\npreprint, \"A Fovea-Like Representation of Space in Mouse Visual Cortex\", but the\nclaims were written from its version of record, van Beest, Mukherjee,\nKirchberger et al., \"Mouse visual cortex contains a region of enhanced spatial\nresolution\" (Nature Communications 12:4029, 2021), with its supplement and peer\nreview file; no PDF renderer was available, so figure values come from the text\nlayer. The paper maps population receptive fields (pRFs) with wide-field\nimaging in Thy1-GCaMP6f mice and reports a region of small pRFs, the focea, at\nazimuth 0 and elevation 20 deg, with pRF size linear in the distance from it,\nthen tests it with laminar electrophysiology, two-photon imaging of V1 and\nhigher areas, a go/no-go acuity task and head and eye tracking of freely moving\nmice. The claims file's author read the wide-field fit code on GitHub, and the\nattempt's author read the analysis code deposited in the dataset. The wide-field\nclaims were tested on the authors' per-hemisphere bins and stored regressions\nand on one session refitted from its responses: the fit (r = 0.9888), the size\nrange, the minimum at azimuth +5 and elevation +20 deg and the magnification\nnear the vertical meridian reproduce, and the mean slope of 0.781 matches, but\nthe per-pixel r2 is 0.782 and 0.838 by side, below 0.81 on one. The ephys slope\nof 0.0380 over 1794 sites reproduces, but depends on a cut of sites beyond 50\ndeg eccentricity that the Methods do not state (0.0057, p = 0.5, without it).\n`fig2d-layers-similar-slopes` was not reproduced under the Methods' r2 above\n0.33; a question to a reader in `questions/beest-2019.yaml` moved the criterion\nto the r2 above 0.3 of the deposited Fig. 2d code, which gives the paper's\ncounts, and the claim reproduced with an ANCOVA p of 0.0502. The two-photon\nscatter claims reproduce, `fig4h-scatter-analysis-slope` only under the\nmean-centre reading (0.2735, 0.0015 inside the bound), while the cell number\nper window falls with r-eccentricity in M1 and M3, so\n`fig4i-cell-number-not-related` is not reproduced; the CMF bounds of Fig. 4c and\nthe 100 um intercept of Fig. 5d hold only in part. The behavioural acuity task,\nthe head and eye tracking, the area maps, the pooled pixels and the rotated\nsessions are not deposited, which blocks the twelve. Round 1 asked for a table\nof the field-sign patches behind the V1 stand-in, the deposited code lines and\nthe dataset's descriptor to be printed, the session's mouse to be identified,\nand variants for fig4e, fig4i, figs6 and the binocular scatter, all added\nwithout changing an outcome; round 2 found that 44.0 was called one grid step\ninside the bound where it equals it, that the session's mouse was stated where\nonly resemblance was shown, and a wrong draw count in the summary, which were\ncorrected. The author's session ran from 18:44 to about 20:07 UTC, and the\nnotebook ran in 11.6 min at first, with peak memory 3.4 GB, and 26.7 min at\nthe end; the only failures were transient 500 errors from the data proxy,\nhandled by retries.\n\nThe dataset holds none of the behavioural data of Fig. 7 or the head and eye\ntracking of Fig. 8, though the paper's Data availability statement says all\ndata are at this DOI, and seven findings cannot be tested (major); the\ndescriptor lists seven files, for Figures 1 to 6. The wide-field data are\nper-hemisphere bins and stored regression results for 11 mice, with pixel-level\ndata for one session and one hemisphere only; the pooled pixel arrays the\ndeposited figure code loads (MegaA, MegaE, MegaP) are not in\nFoceaPaper_WideFieldStats.mat, and there are no visual-area maps, no data of\nthe 17 unilaterally imaged mice and no rotated-mouse sessions, so five\nwide-field findings cannot be tested and two others only on the authors'\nsummaries, though the descriptor says all figures can be regenerated (major).\nThe elevation-bin counts eN are identical to the azimuth-bin counts aN in all\n22 hemispheres, and 41 elevation bins hold a mean pRF size while their count is\n0. In RF_analysis_everything.mat MouseIDs 10, 12, 13, 15 and 28 each carry two\nanimal names and Zeus and Lead each carry two MouseIDs (31 names, 28 IDs). The\nhigher-area table has no mouse column, the cell file has no r2 or BVI, and the\nexample session names no mouse, date or session; its fitted sizes most resemble\nJules or CaptainKoons (all minor). In the paper's deposited code, Fig. 2d keeps\nsites with r2 above 0.3 where the Methods state 0.33, Fig. 2c drops sites\nbeyond 50 deg eccentricity without the Methods saying so, and the Fig. 4e\nbootstrap sets nboots = 3, which cannot give the reported p < 0.01. No\nquestions are put to the paper's authors.\n\nThe author's points on the protocol: it does not say whether results that exist\nonly as the authors' stored outputs may be read from the dataset, and they were\nused with the one recomputable hemisphere checked against them; the clock check\ndoes not apply, as no file holds time series; V1 is not delineated in the\ndataset and was approximated from field sign; several criteria have no partial\nrule, and the protocol's general definition was used; it does not say how to\nrecord a reading that cannot be run, and each was listed as a deviation; the\nEBRAINS data proxy answers no HEAD requests and its listing sometimes returns\n500, so files were listed with retries; and the MATLAB tables need mat-io,\nwhich opens only paths, so it was given an in-memory open.\n"
}
```

```
File created successfully at: docs/pilot-notes/beest-2019-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/beest-2019-01.md",
 "content": "The paper's central wide-field finding held up in this data: pRFs are smallest near azimuth 0 and elevation 20 deg, the \"focea\", and grow with distance from it, though mostly on the authors' binned summaries, as pixels are deposited for one session only. The weak rise of spiking RF size with eccentricity and the lower two-photon RF scatter near the focea also held. The higher behavioural acuity at the focea and the eye and head tracking results could not be tested, as those data are not in the dataset. Some fit and magnification details held only in part, and one control failed: cell numbers per window fell with eccentricity.\n"
}
```

```
File created successfully at: summaries/beest-2019-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/beest-2019-01.md docs/pilot-notes/*.md | sort -n | tail -8; grep -c "—\|rather\|\*\*" docs/pilot-notes/beest-2019-01.md summaries/beest-2019-01.md; git status --short
```

```
1802 docs/pilot-notes/wong-campos-2023-01.md
   1814 docs/pilot-notes/bech-2026-01.md
   1815 docs/pilot-notes/semenov-2026-04.md
   1839 docs/pilot-notes/fan-2024-01.md
   1907 docs/pilot-notes/plitt-2023-01.md
   1941 docs/pilot-notes/laquitaine-2024-01.md
   1991 docs/pilot-notes/liu-2026-04.md
 687536 total
docs/pilot-notes/beest-2019-01.md:0
summaries/beest-2019-01.md:0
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
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -w summaries/beest-2019-01.md docs/pilot-notes/beest-2019-01.md
```

```
109 summaries/beest-2019-01.md
1033 docs/pilot-notes/beest-2019-01.md
1142 total
```

**Agent**

I wrote the two files and changed nothing else. The other untracked files in the working tree were already there and I left them alone. `targets/dandisets.json` only lists DANDI datasets and has no entry for this EBRAINS dataset, so the CatalystNeuro opening sentence does not apply. The summary is 109 words in four sentences.

**`docs/pilot-notes/beest-2019-01.md`**

# beest-2019, van Beest et al. 2019

Fourteen claims reproduced on the dataset, three partially, one not reproduced and twelve blocked, all twelve for missing data. No outcome rests on an assumption. The first verification round agreed with 29 of the 30 outcomes and gave `fig1d-prf-size-range` as partially reproduced where the record had reproduced, as the test rests on one session fitted with a reduced set of Gaussians and its low end of 44.0 deg sits on the bound; the author kept reproduced with the disagreement recorded. The second round agreed with all 30, including that claim, and nothing was proposed after it, so there was no third round. It pins version v1, the only one published. The registry names the SSRN preprint, "A Fovea-Like Representation of Space in Mouse Visual Cortex", but the claims were written from its version of record, van Beest, Mukherjee, Kirchberger et al., "Mouse visual cortex contains a region of enhanced spatial resolution" (Nature Communications 12:4029, 2021), with its supplement and peer review file; no PDF renderer was available, so figure values come from the text layer. The paper maps population receptive fields (pRFs) with wide-field imaging in Thy1-GCaMP6f mice and reports a region of small pRFs, the focea, at azimuth 0 and elevation 20 deg, with pRF size linear in the distance from it, then tests it with laminar electrophysiology, two-photon imaging of V1 and higher areas, a go/no-go acuity task and head and eye tracking of freely moving mice. The claims file's author read the wide-field fit code on GitHub, and the attempt's author read the analysis code deposited in the dataset. The wide-field claims were tested on the authors' per-hemisphere bins and stored regressions and on one session refitted from its responses: the fit (r = 0.9888), the size range, the minimum at azimuth +5 and elevation +20 deg and the magnification near the vertical meridian reproduce, and the mean slope of 0.781 matches, but the per-pixel r2 is 0.782 and 0.838 by side, below 0.81 on one. The ephys slope of 0.0380 over 1794 sites reproduces, but depends on a cut of sites beyond 50 deg eccentricity that the Methods do not state (0.0057, p = 0.5, without it). `fig2d-layers-similar-slopes` was not reproduced under the Methods' r2 above 0.33; a question to a reader in `questions/beest-2019.yaml` moved the criterion to the r2 above 0.3 of the deposited Fig. 2d code, which gives the paper's counts, and the claim reproduced with an ANCOVA p of 0.0502. The two-photon scatter claims reproduce, `fig4h-scatter-analysis-slope` only under the mean-centre reading (0.2735, 0.0015 inside the bound), while the cell number per window falls with r-eccentricity in M1 and M3, so `fig4i-cell-number-not-related` is not reproduced; the CMF bounds of Fig. 4c and the 100 um intercept of Fig. 5d hold only in part. The behavioural acuity task, the head and eye tracking, the area maps, the pooled pixels and the rotated sessions are not deposited, which blocks the twelve. Round 1 asked for a table of the field-sign patches behind the V1 stand-in, the deposited code lines and the dataset's descriptor to be printed, the session's mouse to be identified, and variants for fig4e, fig4i, figs6 and the binocular scatter, all added without changing an outcome; round 2 found that 44.0 was called one grid step inside the bound where it equals it, that the session's mouse was stated where only resemblance was shown, and a wrong draw count in the summary, which were corrected. The author's session ran from 18:44 to about 20:07 UTC, and the notebook ran in 11.6 min at first, with peak memory 3.4 GB, and 26.7 min at the end; the only failures were transient 500 errors from the data proxy, handled by retries.

The dataset holds none of the behavioural data of Fig. 7 or the head and eye tracking of Fig. 8, though the paper's Data availability statement says all data are at this DOI, and seven findings cannot be tested (major); the descriptor lists seven files, for Figures 1 to 6. The wide-field data are per-hemisphere bins and stored regression results for 11 mice, with pixel-level data for one session and one hemisphere only; the pooled pixel arrays the deposited figure code loads (MegaA, MegaE, MegaP) are not in FoceaPaper_WideFieldStats.mat, and there are no visual-area maps, no data of the 17 unilaterally imaged mice and no rotated-mouse sessions, so five wide-field findings cannot be tested and two others only on the authors' summaries, though the descriptor says all figures can be regenerated (major). The elevation-bin counts eN are identical to the azimuth-bin counts aN in all 22 hemispheres, and 41 elevation bins hold a mean pRF size while their count is 0. In RF_analysis_everything.mat MouseIDs 10, 12, 13, 15 and 28 each carry two animal names and Zeus and Lead each carry two MouseIDs (31 names, 28 IDs). The higher-area table has no mouse column, the cell file has no r2 or BVI, and the example session names no mouse, date or session; its fitted sizes most resemble Jules or CaptainKoons (all minor). In the paper's deposited code, Fig. 2d keeps sites with r2 above 0.3 where the Methods state 0.33, Fig. 2c drops sites beyond 50 deg eccentricity without the Methods saying so, and the Fig. 4e bootstrap sets nboots = 3, which cannot give the reported p < 0.01. No questions are put to the paper's authors.

The author's points on the protocol: it does not say whether results that exist only as the authors' stored outputs may be read from the dataset, and they were used with the one recomputable hemisphere checked against them; the clock check does not apply, as no file holds time series; V1 is not delineated in the dataset and was approximated from field sign; several criteria have no partial rule, and the protocol's general definition was used; it does not say how to record a reading that cannot be run, and each was listed as a deviation; the EBRAINS data proxy answers no HEAD requests and its listing sometimes returns 500, so files were listed with retries; and the MATLAB tables need mat-io, which opens only paths, so it was given an in-memory open.

**`summaries/beest-2019-01.md`**

The paper's central wide-field finding held up in this data: pRFs are smallest near azimuth 0 and elevation 20 deg, the "focea", and grow with distance from it, though mostly on the authors' binned summaries, as pixels are deposited for one session only. The weak rise of spiking RF size with eccentricity and the lower two-photon RF scatter near the focea also held. The higher behavioural acuity at the focea and the eye and head tracking results could not be tested, as those data are not in the dataset. Some fit and magnification details held only in part, and one control failed: cell numbers per window fell with eccentricity.

## End of run

12 turns, 1 minutes, $0.92 at API prices, result: success.
