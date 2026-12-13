# tanmy-2026 · recorder · run 48975839214

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py tanmy-2026; ls transcripts/tanmy-2026/; cat attempts/tanmy-2026-01.yaml
```

```
<persisted-output>
Output too large (62.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e38c749e-4def-48d5-ad1b-183051ee162f/tool-results/b38lhnmkb.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [002058](https://dandiarchive.org/dandiset/002058) | [Tanmy et al. 2026](https://doi.org/10.1007/s10162-026-01066-8) | 6 | 10 | 8 | 2 | [`tanmy-2026`](entries/tanmy-2026) |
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
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/tanmy-2026-01.yaml; echo ====; cat claims/tanmy-2026.yaml
```

```
<persisted-output>
Output too large (102.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e38c749e-4def-48d5-ad1b-183051ee162f/tool-results/bsrde4qop.txt

Preview (first 2KB):
schema_version: 3
id: tanmy-2026-01
datasets:
- archive: dandi
  id: "002058"
  version: 0.261204.1934
  doi: 10.48324/dandi.002058/0.261204.1934
  relation: primary
paper: doi:10.1007/s10162-026-01066-8
date: 2026-12-12
entry: tanmy-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 knierim-2000-02; do echo "=== $f"; cat $f.md; done
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e38c749e-4def-48d5-ad1b-183051ee162f/tool-results/bdnyu4c65.txt

Preview (first 2KB):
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
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e38c749e-4def-48d5-ad1b-183051ee162f/tool-results/bdnyu4c65.txt"
}
```

```
1	=== adams-2017-01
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
[... 511 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e38c749e-4def-48d5-ad1b-183051ee162f/tool-results/bsrde4qop.txt"
}
```

```
1	schema_version: 3
2	id: tanmy-2026-01
3	datasets:
4	- archive: dandi
5	  id: "002058"
6	  version: 0.261204.1934
7	  doi: 10.48324/dandi.002058/0.261204.1934
8	  relation: primary
9	paper: doi:10.1007/s10162-026-01066-8
10	date: 2026-12-12
11	entry: tanmy-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 830 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e38c749e-4def-48d5-ad1b-183051ee162f/tool-results/bsrde4qop.txt",
 "offset": 851,
 "limit": 300
}
```

```
851	      totalArea counts the distance from the baseline over the whole recording, below it too
852	      (reproduced, median ratio 1.001, 72 of 74). Both are now variants for every area claim, with
853	      the whole-trace measure computed for all recordings and the authors' own values where they
854	      exist. The whole-trace area does not decline with age (NMDA 98.4, 78.4, 83.4 under D1b), so it
855	      is not the paper's area; the authors' totalPeakArea gives NMDA 94.2, 32.4 and 9.7, the same
856	      pattern as here. Outcome unchanged.
857	  - claim: fig1-nmda-p7-p14-area-not-amplitude
858	    agrees: true
859	    outcome: partially_reproduced
860	    reason: Agrees with the outcome; the conclusion matches the outputs.
861	    response: No change.
862	  - claim: fig2b-dnqx-blocks-ampa
863	    agrees: true
864	    outcome: reproduced
865	    reason: The numbers meet reading (a) in 4 of 4, but the assumption that each "DNQX-Normalized"
866	      window holds AMPA under DNQX is not reasonable for every window. sub-22-017-1 and -2 share one
867	      AMPA-DNQX trace of about 18 min; the window of sub-22-017-2 starts one minute after the AMPA
868	      peak, in the decay of the AMPA response; the windows of sub-22-017-1 and sub-22-018-2 cannot
869	      be placed. Only sub-22-018-1 has a window clearly after the response, ratio 0.42 (0.45 as the
870	      running-minimum rise), meeting (a) but not (b). The outcome is right by the letter of the
[... 280 more lines not kept]
```

**Agent**

Read the attempt record; now the claims' sources and the reports.

**Agent calls Bash**

```bash
cd  grep -nE "^- id:|^  source:|^  statement:" claims/tanmy-2026.yaml; grep -n "abstract\|Abstract" claims/tanmy-2026.yaml | head; python - <<'E'
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
for x in (it if isinstance(it,list) else it.values()):
    if '002058' in json.dumps(x)[:300]: print(json.dumps(x,indent=1))
E
wc -w transcripts/tanmy-2026/*-report.md
```

```
71:- id: table1-percent-change-consistent
72:  statement: In example ROIs, raw baseline fluorescence varies substantially across individual
75:  source: Methods, Data Analyses, paragraph 1; Table 1
102:- id: fig1h-ap5-blocks-nmda
103:  statement: The NMDAR antagonist AP5 (50 uM) almost completely abolishes NMDA-evoked Ca2+
105:  source: Results, NMDA-induced Ca2+ Signaling is Developmentally Downregulated, paragraph 1;
118:- id: fig1j-nmda-amplitude
119:  statement: NMDA-evoked Ca2+ peak amplitude declines with age, 32.7 +/- 4.0% at P7 (N = 22),
122:  source: Figure 1J; Table 2; Results, NMDA-induced Ca2+ Signaling is Developmentally
150:- id: fig1k-nmda-area
151:  statement: The area of NMDA-evoked Ca2+ responses declines with age, 81.91 +/- 12.47 AU at P7,
153:  source: Figure 1K; Table 2
180:- id: fig1-nmda-p7-p14-area-not-amplitude
181:  statement: Between P7 and P14 the NMDA response area falls significantly, while the fall in
184:  source: Results, NMDA-induced Ca2+ Signaling is Developmentally Downregulated, paragraph 2;
197:- id: fig2b-dnqx-blocks-ampa
198:  statement: The AMPAR antagonist DNQX (50 uM) largely abolishes AMPA-evoked Ca2+ responses, so
200:  source: Results, AMPA-induced Ca2+ Signaling..., paragraph 1; Figure 2B
207:- id: fig2d-ampa-amplitude
208:  statement: AMPA-evoked Ca2+ peak amplitude declines with age, 23.0 +/- 4.0% at P7 (N = 19),
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 -A15 '"002058"' targets/dandisets.json | head -40; cd transcripts/tanmy-2026; for f in author-report claims-report claims-check-report author-revise-1-report author-revise-2-report; do echo "=== $f"; cat $f.md; done
```

```
10343-   "catalystneuro": []
10344-  },
10345-  {
10346:   "dandiset": "002058",
10347-   "name": "Development of calcium signaling in postsynaptic neurons of the medial nucleus of the trapezoid body in the mouse",
10348-   "published_version": "0.261204.1934",
10349-   "asset_count": 251,
10350-   "size_gb": 388.57,
10351-   "data_standards": [
10352-    "Neurodata Without Borders (NWB)"
10353-   ],
10354-   "species": [
10355-    "Mus musculus - House mouse"
10356-   ],
10357-   "approaches": [
10358-    "microscopy approach; cell population imaging"
10359-   ],
10360-   "papers": [
10361-    {
=== author-report
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 10360,10380p targets/dandisets.json; cat transcripts/tanmy-2026/verifier-1-report.md | head -80
```

```
"papers": [
    {
     "doi": "10.1007/s10162-026-01066-8",
     "title": "Development of Calcium Signaling in Postsynaptic Neurons of the Medial Nucleus of the Trapezoid Body in the Mouse",
     "relation": "IsPublishedIn",
     "resource_type": null,
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "002092",
   "name": "'Theta-paced stimulation of the thalamic nucleus reuniens entrains mPFC-HPC oscillations and facilitates the acquisition of extinction memories' data",
   "published_version": "0.261119.2120",
   "asset_count": 16,
   "size_gb": 74.64,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
   ],
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/### B/,$p' transcripts/tanmy-2026/verifier-2-report.md; head -5 README.md; grep -n "| 6 | 10" README.md | head -2; grep -n "^|.*Reproduced\|^| Dandiset" README.md | head
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
```

**Agent calls Bash**

```bash
cd  grep -n "^##\|^\*\*" transcripts/tanmy-2026/verifier-2-report.md | head -30; grep -rn "Dandiset |" README.md docs/*.md 2>/dev/null | head -3; grep -n "def \|header\|Reproduced" tools/readme_row.py | head
```

```
1:**Verifier report, round 2: Tanmy, Wang & Lu (2026), DANDI:002058 0.261204.1934**
5:### 1. Outcomes and assumptions
21:### 2. Sentences the printed numbers do not support
36:### 3. Round-1 points
38:**Resolved:**
52:**Remaining, bearing on conclusions:**
66:### 4. Critical findings
docs/conversion-tracker.md:7:| Dandiset | Paper | Findings | Conversion code | Drive folder | Converted by | Status |
31:def lead(record: dict) -> str:
41:def claim_kinds(record: dict) -> dict[str, str]:
49:def row(name: str) -> str:
75:def main() -> int:
```

**Agent calls Bash**

```bash
cd  sed -n 41,75p tools/readme_row.py; sed -n 36,80p transcripts/tanmy-2026/verifier-2-report.md
```

```
def claim_kinds(record: dict) -> dict[str, str]:
    path = paper_records.claims_for_attempt(record)
    if path is None:
        raise SystemExit(f"error: no claims file for {record['paper']}")
    data = yaml.load(path.read_text(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    return {c["id"]: "link" if c.get("kind") == "link" else c.get("data", "dataset") for c in data["claims"]}


def row(name: str) -> str:
    found = attempt_of(name)
    if found is None:
        raise SystemExit(f"error: no attempt on {name}")
    record, entry_dir = found
    if record.get("deprecated"):
        # No counts, and its claims file may be gone (replaced when the paper behind the data changed).
        cells = ["–"] * len(COLUMNS)
    else:
        kinds = claim_kinds(record)
        cells = []
        for outcome in COLUMNS:
[... 60 more lines not kept]
```

**Agent**

The dataset's `catalystneuro` field is empty, so the notes won't have a conversion sentence. I'm writing the two files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/tanmy-2026-01.md",
 "content": "# tanmy-2026, Tanmy et al. 2026\n\nSix claims reproduced, ten partially, eight not reproduced and two blocked,\nboth as `metadata_insufficient`. Eight outcomes rest on an assumption, most on\nthe baseline frames of the normalized traces, and the others on the names of\nthe authors' antagonist windows and on the rule that tells an AP from the\nstimulus artifact. The first verification round agreed with 21 of the 26\noutcomes and gave `fig1-nmda-p7-p14-area-not-amplitude` as partially\nreproduced where the record had reproduced, `fig2d-ampa-amplitude` and\n`fig2e-ampa-area` as not reproduced where it had partially reproduced,\n`fig5-ap-probability-bimodal` as not reproduced where it had partially\nreproduced, and `fig3-dhpg-p7-to-p14` as reproduced where it had not\nreproduced; the author took the first four and moved `fig3-dhpg-p7-to-p14` to\npartially reproduced, as the baseline adopted in reply gives three of its four\nconditions. The second round agreed with all 26, and nothing was proposed\nafter it, so there was no third round. It pins version 0.261204.1934, the\nonly published version; the paper cites none. The paper, Tanmy, Wang and Lu,\n\"Development of Calcium Signaling in Postsynaptic Neurons of the Medial\nNucleus of the Trapezoid Body in the Mouse\" (J Assoc Res Otolaryngol), images\nGCaMP6f in MNTB slices from mice at P7, P14 and P21 and reports that the Ca2+\nresponses to bath NMDA, AMPA and DHPG decline with age, AMPA the least, that\nAP5, DNQX and LY367385 with MPEP block them, that responses to afferent\ntrains at 10, 50 and 100 Hz rise with frequency and decline with age, that AP\nprobability does not differ with age, and that GABA with glycine evokes small\nresponses that decline from P1 to P7. The claims were written from the\nversion of record without its figures; the paper has no supplement and no\ncode (the analysis was done in ImageJ and Prism), and six details are left\nopen (D1 to D6), among them the baseline frames and the unit of the area. The\nNWB files hold the raw movies only, so every calcium measure comes from the\nauthors' ROI-averaged traces in the Excel and Prism files embedded in them,\nand the whole-cell trains were recovered from the stimulus artifacts. The\nTable 1 example ROIs were found and give 57.0, 19.7 and 10.6%, and the AP5 and\nDNQX blocks reproduce on the authors' named windows, the DNQX block resting on\none clean window at the margin (ratio 0.42). The NMDA amplitude is 29.35,\n16.46 and 5.36%, P7 within tolerance and P14 and P21 not, and the NMDA and\nDHPG declines hold in order but only partly in value (DHPG ANOVA p = 0.032\nagainst the paper's < 0.0001). The AMPA response is higher at P14 than at P7\nunder every reading and P7 against P21 is not significant (Dunn p = 0.098), so\nthe AMPA amplitude and area claims are not reproduced, while AMPA keeping the\nlargest share of its P7 response at P21 reproduces (P21/P7 0.670 against\n0.183 and 0.330). Figure 4 holds for the area only, narrowly (5.32 against an\nSEM of 6.15). AP probability does not differ with age, but its mean is 42.0%,\nnot about 50%, and 32% of cells are above 50%, so the bimodal claim fails.\nThe frequency dependence reproduces, the three Table 3 rows do not, and the\ndevelopmental decline holds in 4 of 6 series. The GABA/glycine decline is not\nsignificant (p 0.06 to 0.15), with R = -0.284 (p = 0.23) against -0.616.\nThe mGluR antagonist block and the spikes during bath agonists are blocked, as\nno file names LY367385, MPEP or an agonist. Round 1 found that the baseline\nin use was not the claims file's reading, that the AP count counted stimulus\nartifacts that cross -20 mV, that the antagonist windows could start on the\ndecaying agonist response, that Tukey was shown where the omnibus test was\nKruskal-Wallis, that the test of a residual AMPA signal at P21 cannot fail,\nand that one sheet had an x column in frames; in reply the baseline became the\nmean of the frames before drug onset, which Table 1's per-cell baselines\nmatch to within 0.5 AU, moving `fig1j-nmda-amplitude` from reproduced to\npartially reproduced and `fig4-relative-contributions` from not reproduced to\npartially reproduced, the trains were found from the artifacts alone with a\nshape rule checked against the authors' blanked charts, and the P21 question\nwent to a reader in `questions/tanmy-2026.yaml`. Round 2 found that the DNQX\nwindows do not support the assumption, that the areas disagreed with the\nauthors' Prism totalArea, that the amplitude measure is positive on noise\nalone, and seven sentences the outputs did not support, which were corrected;\nin reply the area here was shown to match the authors' peak area (median\nratio 0.999, 64 of 72 within 10%), and window-free and noise-subtracted\nvariants were added, with no outcome changed. The author's analysis ran from\n08:33 to about 09:52 UTC, and the notebook ran in 381 s at first and 485 s at\nthe end. Nothing failed; ten odd files that git showed as untracked were\ncharacter devices the sandbox created before the run, and were left alone.\n\nThe most consequential findings are copies the files do not mark (critical):\neight normalized ROI-averaged traces are each filed in two or three files,\nfour of them under different agonists or age groups (the same trace is NMDA\nat P14 in sub-25-059-1 and DHPG at P7 in sub-25-081-2, and one AMPA trace\nappears at P8, P14 and P21); 26 of the authors' stimulation response windows\nare identical across 28 of the 52 stimulation files, one 100 Hz window in six\nanimals at P7, P14 and P21; and sub-22-017-1 and sub-22-017-2 hold the same\n30-min AMPA-DNQX trace, while in two of the four DNQX files the window is not\npart of the trace stored in the same file. The NWB files hold no ROIs,\nsegmentation or fluorescence traces and no times of drug application or\nstimulation, and the measured traces exist only in Excel and Prism files\nembedded as opaque bytes and JSON under /scratch (major). The Prism projects\ncarry sheets copied from other experiments, the same \"DHPG-area\" trace in\nthose of 18 subjects (major). Eight subject_ids carry two dates of birth,\nthree files name another animal in their folder, and one file gives P8 for a\nrecording identical to one at P1 (major). The ten whole-cell files store no\nstimulus channel, train frequency, agonist or drug time (major), and they hold\nregular 3 to 5 Hz trains in the October 2024 cells, a protocol the paper does\nnot describe. The counts differ from the paper's (for example AMPA files 17,\n20 and 22 against 19, 21 and 22, and whole-cell cells with trains 24, 22 and\n13 against 29, 20 and 16), with four AMPA and DHPG files at P13 (minor), and\none sheet's x column counts frames, which makes its area 20 times too large\n(273 against 13.7; minor). In the paper, Table 3 prints the 10 Hz P21\namplitude as 8.0 +/- 0.2%, where the data give 0.77%, a misplaced decimal.\nFive questions are put to the paper's authors: which frames set the baseline,\nwhether the area unit is percent times minutes, how the antagonists were\napplied and which part of each 30-min recording was measured, how stimulus\nartifacts were excluded when APs were counted, and whether the P13 files and\nthe GABA/glycine files at P14 and P21 were excluded or misaged.\n\nThe author's points on the protocol: Reader step 3 accepts a match under any\nlisted reading while step 1.6 asks to adopt the best-supported reading, and\n1.6 was followed for the baseline; the claims file's area units left out the\nauthors' percent times minutes, which was added as the criterion asks for the\nreading that brings P7 within tolerance; it does not say whether analysis\nfiles embedded in the dataset count as data, and they were treated as data;\ncounting each recording once does not say which label to keep, and copies\nunder different labels were dropped; the clock check could not be made, as no\nfile records drug or stimulus times; it does not say whether labels may be\nrecovered from the signal or the claim blocked, and the trains were recovered;\nand `measured` is to hold the first listed reading, which clashes with an\nadopted assumption, so the adopted reading's values were recorded.\n"
}
```

```
File created successfully at: docs/pilot-notes/tanmy-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/tanmy-2026-01.md",
 "old_string": "alone, and seven sentences the outputs did not support, which were corrected;\nin reply",
 "new_string": "alone, and seven sentences the outputs did not support, which were corrected,\nand outside its request it rated the shared AMPA-DNQX trace critical, which\nthe author took; in reply"
}
```

```
The file docs/pilot-notes/tanmy-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/tanmy-2026-01.md",
 "content": "In this dataset the decline with age of NMDA- and DHPG-evoked calcium responses in MNTB neurons holds in direction, though most group means differ from the paper's, while the AMPA response does not decline from P7 and is larger at P14. The AP5 and DNQX blocks hold; the mGluR antagonist block could not be tested, as no file records those drugs. Synaptic responses rise with stimulation frequency, but the Table 3 values and age differences are not reproduced, and the decline of GABA/glycine responses after birth is not significant. The paper does not say which frames set the baseline, and outcomes shift with that choice. Several traces and response windows are filed under more than one animal, agonist or age.\n"
}
```

```
File created successfully at: summaries/tanmy-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/tanmy-2026-01.md; grep -c "—\|rather\|\*\*" summaries/tanmy-2026-01.md docs/pilot-notes/tanmy-2026-01.md; git status --short
```

```
120 summaries/tanmy-2026-01.md
summaries/tanmy-2026-01.md:0
docs/pilot-notes/tanmy-2026-01.md:0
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
?? docs/pilot-notes/tanmy-2026-01.md
?? scripts
?? summaries/tanmy-2026-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/tanmy-2026-01.md",
 "old_string": "though most group means differ from the paper's, while",
 "new_string": "though most group means differ, while"
}
```

```
The file summaries/tanmy-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote the notes in `docs/pilot-notes/tanmy-2026-01.md` and the summary in `summaries/tanmy-2026-01.md`. No other file was changed and nothing is committed. The dataset's `catalystneuro` field is empty, so the notes have no CatalystNeuro sentence. Some untracked files such as `.bashrc` and `scripts` were already in the checkout when I started. The author's report says the sandbox created them, and I didn't touch them.

# tanmy-2026, Tanmy et al. 2026

Six claims reproduced, ten partially, eight not reproduced and two blocked, both as `metadata_insufficient`. Eight outcomes rest on an assumption, most on the baseline frames of the normalized traces, and the others on the names of the authors' antagonist windows and on the rule that tells an AP from the stimulus artifact. The first verification round agreed with 21 of the 26 outcomes and gave `fig1-nmda-p7-p14-area-not-amplitude` as partially reproduced where the record had reproduced, `fig2d-ampa-amplitude` and `fig2e-ampa-area` as not reproduced where it had partially reproduced, `fig5-ap-probability-bimodal` as not reproduced where it had partially reproduced, and `fig3-dhpg-p7-to-p14` as reproduced where it had not reproduced; the author took the first four and moved `fig3-dhpg-p7-to-p14` to partially reproduced, as the baseline adopted in reply gives three of its four conditions. The second round agreed with all 26, and nothing was proposed after it, so there was no third round. It pins version 0.261204.1934, the only published version; the paper cites none. The paper, Tanmy, Wang and Lu, "Development of Calcium Signaling in Postsynaptic Neurons of the Medial Nucleus of the Trapezoid Body in the Mouse" (J Assoc Res Otolaryngol), images GCaMP6f in MNTB slices from mice at P7, P14 and P21 and reports that the Ca2+ responses to bath NMDA, AMPA and DHPG decline with age, AMPA the least, that AP5, DNQX and LY367385 with MPEP block them, that responses to afferent trains at 10, 50 and 100 Hz rise with frequency and decline with age, that AP probability does not differ with age, and that GABA with glycine evokes small responses that decline from P1 to P7. The claims were written from the version of record without its figures; the paper has no supplement and no code (the analysis was done in ImageJ and Prism), and six details are left open (D1 to D6), among them the baseline frames and the unit of the area. The NWB files hold the raw movies only, so every calcium measure comes from the authors' ROI-averaged traces in the Excel and Prism files embedded in them, and the whole-cell trains were recovered from the stimulus artifacts. The Table 1 example ROIs were found and give 57.0, 19.7 and 10.6%, and the AP5 and DNQX blocks reproduce on the authors' named windows, the DNQX block resting on one clean window at the margin (ratio 0.42). The NMDA amplitude is 29.35, 16.46 and 5.36%, P7 within tolerance and P14 and P21 not, and the NMDA and DHPG declines hold in order but only partly in value (DHPG ANOVA p = 0.032 against the paper's < 0.0001). The AMPA response is higher at P14 than at P7 under every reading and P7 against P21 is not significant (Dunn p = 0.098), so the AMPA amplitude and area claims are not reproduced, while AMPA keeping the largest share of its P7 response at P21 reproduces (P21/P7 0.670 against 0.183 and 0.330). Figure 4 holds for the area only, narrowly (5.32 against an SEM of 6.15). AP probability does not differ with age, but its mean is 42.0%, not about 50%, and 32% of cells are above 50%, so the bimodal claim fails. The frequency dependence reproduces, the three Table 3 rows do not, and the developmental decline holds in 4 of 6 series. The GABA/glycine decline is not significant (p 0.06 to 0.15), with R = -0.284 (p = 0.23) against -0.616. The mGluR antagonist block and the spikes during bath agonists are blocked, as no file names LY367385, MPEP or an agonist. Round 1 found that the baseline in use was not the claims file's reading, that the AP count counted stimulus artifacts that cross -20 mV, that the antagonist windows could start on the decaying agonist response, that Tukey was shown where the omnibus test was Kruskal-Wallis, that the test of a residual AMPA signal at P21 cannot fail, and that one sheet had an x column in frames; in reply the baseline became the mean of the frames before drug onset, which Table 1's per-cell baselines match to within 0.5 AU, moving `fig1j-nmda-amplitude` from reproduced to partially reproduced and `fig4-relative-contributions` from not reproduced to partially reproduced, the trains were found from the artifacts alone with a shape rule checked against the authors' blanked charts, and the P21 question went to a reader in `questions/tanmy-2026.yaml`. Round 2 found that the DNQX windows do not support the assumption, that the areas disagreed with the authors' Prism totalArea, that the amplitude measure is positive on noise alone, and seven sentences the outputs did not support, which were corrected, and outside its request it rated the shared AMPA-DNQX trace critical, which the author took; in reply the area here was shown to match the authors' peak area (median ratio 0.999, 64 of 72 within 10%), and window-free and noise-subtracted variants were added, with no outcome changed. The author's analysis ran from 08:33 to about 09:52 UTC, and the notebook ran in 381 s at first and 485 s at the end. Nothing failed; ten odd files that git showed as untracked were character devices the sandbox created before the run, and were left alone.

The most consequential findings are copies the files do not mark (critical): eight normalized ROI-averaged traces are each filed in two or three files, four of them under different agonists or age groups (the same trace is NMDA at P14 in sub-25-059-1 and DHPG at P7 in sub-25-081-2, and one AMPA trace appears at P8, P14 and P21); 26 of the authors' stimulation response windows are identical across 28 of the 52 stimulation files, one 100 Hz window in six animals at P7, P14 and P21; and sub-22-017-1 and sub-22-017-2 hold the same 30-min AMPA-DNQX trace, while in two of the four DNQX files the window is not part of the trace stored in the same file. The NWB files hold no ROIs, segmentation or fluorescence traces and no times of drug application or stimulation, and the measured traces exist only in Excel and Prism files embedded as opaque bytes and JSON under /scratch (major). The Prism projects carry sheets copied from other experiments, the same "DHPG-area" trace in those of 18 subjects (major). Eight subject_ids carry two dates of birth, three files name another animal in their folder, and one file gives P8 for a recording identical to one at P1 (major). The ten whole-cell files store no stimulus channel, train frequency, agonist or drug time (major), and they hold regular 3 to 5 Hz trains in the October 2024 cells, a protocol the paper does not describe. The counts differ from the paper's (for example AMPA files 17, 20 and 22 against 19, 21 and 22, and whole-cell cells with trains 24, 22 and 13 against 29, 20 and 16), with four AMPA and DHPG files at P13 (minor), and one sheet's x column counts frames, which makes its area 20 times too large (273 against 13.7; minor). In the paper, Table 3 prints the 10 Hz P21 amplitude as 8.0 +/- 0.2%, where the data give 0.77%, a misplaced decimal. Five questions are put to the paper's authors: which frames set the baseline, whether the area unit is percent times minutes, how the antagonists were applied and which part of each 30-min recording was measured, how stimulus artifacts were excluded when APs were counted, and whether the P13 files and the GABA/glycine files at P14 and P21 were excluded or misaged.

The author's points on the protocol: Reader step 3 accepts a match under any listed reading while step 1.6 asks to adopt the best-supported reading, and 1.6 was followed for the baseline; the claims file's area units left out the authors' percent times minutes, which was added as the criterion asks for the reading that brings P7 within tolerance; it does not say whether analysis files embedded in the dataset count as data, and they were treated as data; counting each recording once does not say which label to keep, and copies under different labels were dropped; the clock check could not be made, as no file records drug or stimulus times; it does not say whether labels may be recovered from the signal or the claim blocked, and the trains were recovered; and `measured` is to hold the first listed reading, which clashes with an adopted assumption, so the adopted reading's values were recorded.

---

In this dataset the decline with age of NMDA- and DHPG-evoked calcium responses in MNTB neurons holds in direction, though most group means differ, while the AMPA response does not decline from P7 and is larger at P14. The AP5 and DNQX blocks hold; the mGluR antagonist block could not be tested, as no file records those drugs. Synaptic responses rise with stimulation frequency, but the Table 3 values and age differences are not reproduced, and the decline of GABA/glycine responses after birth is not significant. The paper does not say which frames set the baseline, and outcomes shift with that choice. Several traces and response windows are filed under more than one animal, agonist or age.

## End of run

18 turns, 2 minutes, $1.20 at API prices, result: success.
