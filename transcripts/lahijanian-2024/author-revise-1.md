# lahijanian-2024 · author-revise-1 · run 52727376810

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/lahijanian-2024 transcripts/lahijanian-2024 paper questions; cat transcripts/lahijanian-2024/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6776f68-bb75-42fc-9eb7-b56dc1afc962/tool-results/bwweigmss.txt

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

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6776f68-bb75-42fc-9eb7-b56dc1afc962/tool-results/bnxw1whoj.txt

Preview (first 2KB):
Wed Dec 30 10:28:19 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
[... 50 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/lahijanian-2024/verifier-1-report.md"
}
```

```
1	**Verifier report, round 1: doi:10.1038/s41598-024-63727-z on OpenNeuro ds005048 v1.0.1**
2	
3	The claims file has 27 claims, and the notebook tests all of them. My outcomes are 18 reproduced, 7 partially reproduced, 2 not reproduced and 0 blocked. "Main" is the notebook's first row: deposited signals, O2a/O3a linear power, filter a.i.w1, O5a, O6a, O7a, O8a. Bracketed numbers are cell indices.
4	
5	## A. Outcomes
6	
7	| Claim | My outcome | Reason |
8	|---|---|---|
9	| fig1a-psd-peak-40hz | reproduced | [18] The rise is 3.94 dB, t = 6.91, p = 8e-8. The 38–42 Hz maximum is at 40 Hz in the stimulus and 39.45 Hz at rest. All readings agree. |
10	| fig1b-topography | reproduced | [20] Reading (a) holds, 2.80 against 1.67. Reading (b) fails everywhere: P8 ranks 3rd and P3 13th. |
11	| discussion-temporal-lower | reproduced | [22] T7/T8 0.78 and T7/T8/P7/P8 1.67, against 2.74, 2.55 and 3.28. All readings agree. |
12	| fig1c-es-fz-stimulus-vs-rest | reproduced | [24] t(32) = 6.39, p = 3.5e-7 (paper 6.95). All readings agree. |
13	| fig1c-es-variability | reproduced | [26] 7 participants fall within the rest range and 6 exceed twice the mean. 7 of 16 readings give partial (see B7). |
14	| fig2b-rest-f2p-highest | reproduced | [30] t = 6.44 against P2P and 7.41 against F2F. All readings agree. |
15	| fig2b-f2p-increase | reproduced | [32] t = 4.35, p = 1.3e-4 (paper 4.90). All readings agree. |
16	| fig2b-p2p-increase | **not_reproduced** | [34] t = 1.97, p = 0.057 under the main reading. It is significant under three deposited-signal filters (p = 0.028, 0.011, 0.0017) and under none of the `rejected` ones. This rests on the filter assumption (B1). |
17	| fig2b-f2f-no-increase | reproduced | [36] p = 0.888, difference 0.0006, CI [-0.0078, 0.0090]. |
18	| fig2c-order-of-enhancement | reproduced | [38] 0.068 > 0.0098 > 0.0006. One of 10 readings gives partial. |
19	| fig2c-only-40hz | partially_reproduced | [40] 40 Hz is the largest for both sets. The ratio is 4.52 for F2P b
[... 100 more lines not kept]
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
ls transcripts/lahijanian-2024 attempts/*lahijanian* claims/*lahij* questions/*lahij* executed/*lahij*; cat attempts/lahijanian-2024*; cat entries/lahijanian-2024/{README.md,entry.yaml}
```

**Agent calls Bash**

```bash
cat claims/lahijanian-2024*
```

```
<persisted-output>
Output too large (41.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6776f68-bb75-42fc-9eb7-b56dc1afc962/tool-results/bhhu0ar0h.txt

Preview (first 2KB):
ls: cannot access 'questions/*lahij*': No such file or directory
attempts/lahijanian-2024-01.yaml
claims/lahijanian-2024.yaml

executed/lahijanian-2024:
reproduce_lahijanian_2024.ipynb
result.json

transcripts/lahijanian-2024:
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
[... 42 more lines not kept]
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d6776f68-bb75-42fc-9eb7-b56dc1afc962/tool-results/bjcqhjria.txt

Preview (first 2KB):
# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
# on OpenNeuro ds005048.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
# read from a figure are approximate and are never used as expected values.
#
# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
# preprocessing pipeline" (its reference 62), a public wiki page
# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/lahijanian-2024-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/lahijanian-2024.yaml"
}
```

```
1	schema_version: 3
2	id: lahijanian-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds005048
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds005048.v1.0.1
8	  relation: primary
9	paper: doi:10.1038/s41598-024-63727-z
10	date: 2026-12-30
11	entry: lahijanian-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 538 more lines not kept]
```

```
1	# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
2	# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
3	# on OpenNeuro ds005048.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-30, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
8	# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
9	# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
10	# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
11	# read from a figure are approximate and are never used as expected values.
12	#
13	# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
14	# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
15	# preprocessing pipeline" (its reference 62), a public wiki page
16	# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
17	# characters were consulted, through a page summary, for the values in O1; the page is a living
18	# document and may differ from the version the authors used.
19	#
20	# Seen of the dataset. Its title ("40Hz Auditory Entrainment") and the registry's own archive
[... 561 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/lahijanian-2024/gamma40.py"
}
```

```
1	"""Loading and measures for the 40 Hz auditory entrainment EEG of OpenNeuro ds005048.
2	
3	Lahijanian, Aghajan & Vahabi (2024), Scientific Reports, doi:10.1038/s41598-024-63727-z.
4	
5	Each participant has one EEGLAB recording: 19 channels at 250 Hz, already preprocessed, in a .fdt
6	(float32 samples) and a .set file (MATLAB 7.3: ICA weights, dipoles, history). Files are streamed
7	into memory from the pinned snapshot; nothing is written to disk.
8	
9	Where the parameters come from. M and O numbers are those of claims/lahijanian-2024.yaml, whose
10	header takes the method from the paper (M) and lists the readings of what it leaves open (O).
11	
12	- Cleaning. `deposited` is the recording as deposited (O1, last sentence). `rejected` subtracts the
13	  ICs whose dipole has a residual variance of 15% or more or lies outside the brain (O1 reading a;
14	  Methods, EEG recording and preprocessing, "rejecting bad dipoles (sources) for further cleaning
15	  the data"). It is run because the deposited signals still hold every IC. "Inside the brain" is
16	  inside the innermost surface of the head model the files name (standard_vol.mat), or at most 1 mm
17	  outside it, and for a pair of symmetric dipoles the first is used; both are the defaults of
18	  EEGLAB's eeg_dipselect.m. That surface leaves out many shallow dipoles 1 to 4 mm outside it, so
19	  `rejected_rv`, a variant of this module, applies the residual variance alone.
20	- Normalisation to zero mean and unit variance per channel over the whole recording (M2).
[... 494 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/lahijanian-2024/README.md entries/lahijanian-2024/entry.yaml; cat executed/lahijanian-2024/result.json; python3 - <<'E'
import json
nb=json.load(open('entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))
o=open('/tmp/claude/nb.txt','w') if __import__('os').path.isdir('/tmp/claude') else open('nb_dump.txt','w')
ex=json.load(open('executed/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))
for i,c in enumerate(ex['cells']):
    o.write(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source'])+"\n")
    for u in c.get('outputs',[]):
        o.write('--- out\n'+(''.join(u.get('text',[])) or ''.join(u.get('data',{}).get('text/plain',[])))+'\n')
print(o.name, len(nb['cells']))
E
wc /tmp/claude/nb.txt nb_dump.txt
```

```
Exit code 1
# Lahijanian, Aghajan & Vahabi (2024) from OpenNeuro ds005048

Tests the findings of [Lahijanian et al. (2024)](https://doi.org/10.1038/s41598-024-63727-z) on
[OPENNEURO:ds005048](https://openneuro.org/datasets/ds005048/versions/1.0.1), snapshot 1.0.1: EEG of 35
elderly participants (33 in the paper) during trials of a 40 Hz sound. All 27 claims were tested:
18 reproduced, 7 in part, 2 not.

| Claim | Outcome |
|---|---|
| Power at 40 Hz rises significantly during the stimulus, where the spectrum averaged over participants, channels and trials has a peak at 40 Hz that shows the population's response (`fig1a-psd-peak-40hz`) | Reproduced |
| During the stimulus, entrainment is highest over frontal, parietal and occipital channels, with F3, Fz, F4, P3, Pz, P4, O1 and O2 showing the highest entrainment scores (`fig1b-topography`) | Reproduced |
| The entrainment response is weaker in temporal channels than in the frontal, parietal and occipital channels, although the stimulus is auditory (`discussion-temporal-lower`) | Reproduced |
| The entrainment score at Fz is significantly higher during the stimulus than at rest (`fig1c-es-fz-stimulus-vs-rest`) | Reproduced |
| Participants differ in how strongly they respond to the stimulus; not all show notable entrainment (`fig1c-es-variability`) | Reproduced* |
| At rest, the 40 Hz phase locking value is significantly higher among frontal-to-parietal (F2P) sites than among parietal (P2P) or frontal (F2F) sites (`fig2b-rest-f2p-highest`) | Reproduced |
| The 40 Hz phase locking value of F2P sites rises significantly from rest to stimulus (`fig2b-f2p-increase`) | Reproduced |
| The 40 Hz phase locking value of P2P sites rises significantly from rest to stimulus (`fig2b-p2p-increase`) | Not reproduced* |
| The 40 Hz phase locking value of F2F sites does not rise significantly from rest to stimulus (`fig2b-f2f-no-increase`) | Reproduced |
| The rise in 40 Hz phase locking from rest to stimulus is largest for F2P sites, 
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
mv nb_dump.txt $TMPDIR/nb.txt; echo $TMPDIR; git status --short; grep -n '^##### ' $TMPDIR/nb.txt
```

```
/tmp/claude-1001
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
?? scripts
2:##### [0] markdown None
56:##### [1] code None
82:##### [2] markdown None
87:##### [3] code ['sanity']
157:##### [4] code ['sanity']
202:##### [5] markdown None
217:##### [6] code ['finding-dipoles-not-rejected']
246:##### [7] code ['finding-preprocessing-differs']
[... 103 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 740
}
```

```
1	
2	##### [0] markdown None
3	# Reproducing Lahijanian et al. (2024) from OpenNeuro ds005048
4	
5	**Paper.** Lahijanian M, Aghajan H, Vahabi Z (2024). Auditory gamma-band entrainment enhances default
6	mode network connectivity in dementia patients. *Scientific Reports* 14, 13153.
7	[doi:10.1038/s41598-024-63727-z](https://doi.org/10.1038/s41598-024-63727-z). The claims file was
8	written from the full text in PubMed Central (PMC11161471) and the supplement.
9	
10	**Dataset.** [OPENNEURO:ds005048](https://openneuro.org/datasets/ds005048/versions/1.0.1), snapshot
11	1.0.1, doi:10.18112/openneuro.ds005048.v1.0.1. The paper cites 1.0.0. The two snapshots hold the
12	same files with the same checksums, apart from `CHANGES` and `dataset_description.json` (shown
13	below), so every result here is also a result on 1.0.0. 1.0.1 is pinned because it is the
14	snapshot this attempt was asked to read and the newest one, and nothing the analysis uses differs.
15	The data check prints the start of the checksum of each recording read.
16	
17	**What it holds.** One preprocessed EEG recording for each of the 35 participants (19 channels,
18	250 Hz), with the ICA decomposition, the fitted dipoles and the event times. The 33 participants of
19	the paper are P1 to P35 without P6 and P13 (Methods, Participants).
20	
[... 720 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 740,
 "limit": 780
}
```

```
740	## Phase locking at 40 Hz
741	
742	The table gives the four Figure 2b claims' numbers under every reading, with the printed statistics below it.
743	
744	##### [33] code ['plv-readings']
745	rows = []
746	for cleaning, filt in product(g.CLEANINGS, g.FILTERS):
747	    s, q = plv(cleaning, filt, "stim"), plv(cleaning, filt, "rest")
748	    row = {"cleaning": cleaning, "filter": filt}
749	    for k, name in enumerate(g.SETS):
750	        row[name + " rest"], row[name + " diff"] = q[:, k].mean(), (s - q)[:, k].mean()
751	        row[name + " t"], row[name + " p"] = paired(s[:, k], q[:, k])
752	    row["F2P>P2P t"], row["F2P>P2P p"] = paired(q[:, 1], q[:, 2])
753	    row["F2P>F2F t"], row["F2P>F2F p"] = paired(q[:, 1], q[:, 0])
754	    rows.append(row)
755	PLV = pd.DataFrame(rows)
756	print("Every reading of the 40 Hz PLV, 33 participants. diff, t and p compare stimulus with rest.")
757	print(PLV[[c for c in PLV if ">" not in c]].to_string(index=False, float_format="%.3g"))
758	print("\npaper: F2F t = 1.3039, F2P t = 4.8957, P2P t = 3.5254; at rest F2P>P2P t = 8.9443, F2P>F2F t = 5.8607")
759	s, q = plv(*MAIN, "stim"), plv(*MAIN, "rest")
[... 760 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1520
}
```

```
1520	TRIALS = pd.DataFrame(rows)
1521	
1522	##### [79] markdown None
1523	### fig4a-stimulus-above-rest-each-trial
1524	
1525	**Claim.** Over the session, the mean 40 Hz phase locking value in each stimulus trial exceeds that of the rest intervals for F2P and P2P sites.
1526	
1527	Source: Results, Connectivity over time, paragraph 2; Figure 4a.
1528	
1529	##### [80] code ['claim:fig4a-stimulus-above-rest-each-trial']
1530	print("(a) trials above the mean of all rests, of 6; (b) trial and neighbouring-rest pairs with the trial higher, of 10")
1531	print(TRIALS.to_string(index=False))
1532	verdicts(TRIALS, 0)
1533	per = [g.session_means(c) for c in course(*MAIN)]
1534	s, q = np.array([p[0] for p in per]).mean(0), np.array([p[1] for p in per]).mean(0)
1535	for k, name in enumerate(g.SETS):
1536	    print(f"main, {name}: trials {np.round(s[:, k], 3)}, rests {np.round(q[:, k], 3)}")
1537	
1538	C = np.array([c[: 1741] for c in course(*MAIN)])
1539	t = g.course_times(C.shape[1])
[... 897 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; git ls-files scripts | head -3; ls attempts | head -400 | shuf -n 5 --random-source=/dev/zero; grep -ln "^verifications" attempts/*.yaml | tail -3; grep -n -A70 '"verifications"' schemas/attempt*.json | head -150; nproc; free -g
```

```
Wed Dec 30 10:28:36 UTC 2026
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
attempts/zhu-2026-01.yaml
attempts/zhuang-2025-01.yaml
attempts/zynudheen-2026-01.yaml
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p tools/entry.py; grep -n "venv\|uv \|fresh\|def " tools/entry.py | head -80; which uv python3; cat entries/lahijanian-2024/requirements.in; ls ~/.cache 2>/dev/null; ls executed/lahijanian-2024 -la; sed -n 465,520p schemas/attempt*.json; python3 -c "
import re;t=open('attempts/zhu-2026-01.yaml').read();i=t.index('\nverifications');print(t[i:i+2500])"
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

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
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/w; cd $TMPDIR/w; uv venv -q --python 3.13 v 2>&1 | tail -2; VIRTUAL_ENV=$PWD/v uv pip install -q -r entries/lahijanian-2024/requirements.lock.txt 2>&1 | tail -3
cat > dip.py <<'E'
import sys; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g, numpy as np, pickle, os
files=g.listing(); recs=g.load_all(files)
pickle.dump(recs,open('recs.pkl','wb'))
two=0
for r in recs:
    for i,p in enumerate(r['pos']):
        if len(p)>1:
            two+=1
            print(r['s'],i,len(p),p.round(1).tolist(), 'ZERO' if (abs(p).sum(1)==0).any() else '', 'nan' if np.isnan(p).any() else '')
        elif abs(p).sum()==0 or np.isnan(p).any(): print('single bad',r['s'],i,p)
print('two',two)
E
./v/bin/python dip.py; date -u
```

```
Wed Dec 30 10:29:18 UTC 2026
1 1 2 [[-0.0, -36.8, 65.3], [0.0, -36.8, 65.3]]  
1 2 2 [[55.1, -31.6, 34.2], [-55.1, -31.6, 34.2]]  
1 5 2 [[9.0, 67.1, -21.6], [-9.0, 67.1, -21.6]]  
1 7 2 [[-64.5, 10.2, -6.7], [64.5, 10.2, -6.7]]  
1 13 2 [[-73.9, -27.7, 3.8], [73.9, -27.7, 3.8]]  
1 14 2 [[-41.5, 21.7, 60.4], [41.5, 21.7, 60.4]]  
2 13 2 [[22.1, 5.8, 77.1], [-22.1, 5.8, 77.1]]  
3 6 2 [[-55.8, 35.7, 19.6], [55.8, 35.7, 19.6]]  
3 12 2 [[57.7, -13.6, 58.6], [-57.7, -13.6, 58.6]]  
4 7 2 [[-28.4, 72.1, 1.7], [28.4, 72.1, 1.7]]  
4 14 2 [[70.2, 1.8, 12.9], [-70.2, 1.8, 12.9]]  
5 11 2 [[46.3, 48.6, 25.8], [-46.3, 48.6, 25.8]]  
5 14 2 [[74.5, -26.6, -10.4], [-74.5, -26.6, -10.4]]  
6 1 2 [[-43.8, -25.5, 23.1], [43.8, -25.5, 23.1]]  
7 5 2 [[-60.0, -7.4, 48.2], [60.0, -7.4, 48.2]]  
7 9 2 [[-66.2, 7.3, 31.0], [66.2, 7.3, 31.0]]  
7 12 2 [[-54.3, -8.0, 55.0], [54.3, -8.0, 55.0]]  
7 14 2 [[25.1, 11.6, 76.2], [-25.1, 11.6, 76.2]]  
7 15 2 [[32.4, 42.8, 49.2], [-32.4, 42.8, 49.2]]  
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit_g.py <<'E'
p='entries/lahijanian-2024/gamma40.py'
t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
rep('''            # Every filter on the deposited data; the other cleanings with the main filter.
            if with_spectrum and (cleaning == "deposited" or reading == MAIN_FILTER):''',
'''            # Every filter under both readings of O1; the variant `rejected_rv` with the main one.
            if with_spectrum and (cleaning != "rejected_rv" or reading == MAIN_FILTER):''')
rep('''  a pair of symmetric dipoles counting one half each (O10).
''','''  a pair of symmetric dipoles counting one half each (O10).
- Named regions of Figure 3. The paper names no atlas labels. NAMED takes the AAL region of the same
  name for each; "superior frontal" is then the dorsolateral part only (codes 2101 and 2102).
  SUPERIOR_FRONTAL_WIDE, a variant, adds AAL's orbital and medial superior frontal regions.
- Checks that draw random numbers (chance levels, bootstrap, random removal of ICs) take a generator
  seeded from the claim they serve. No outcome is decided by them.
''')
rep('''NOT_CORTEX = (4101''','''SUPERIOR_FRONTAL_WIDE = (2101, 2102, 2111, 2112, 2601, 2602, 2611, 2612)
NOT_CORTEX = (4101''')
rep('''def ranksum_p(a, b):''','''def claim_seeds(claim):
    """The claim's seed (docs/protocol.md, step 3) and the four that show how much it matters."""
    seed = zlib.crc32(f"lahijanian-2024/{claim}".encode())
    return [seed + 1000 * k for k in range(5)]


def shifted_onset_locked(courses, n_trials, rng, draws):
    """Group mean onset-locked courses (draws, epoch, sets) when each participant's whole time course
    is rotated by a random amount first (window times at the end, all trials).

    The curves keep their own noise and smoothness but are no longer tied to the stimulus, so they show
    what the rules of Figure 4b give by chance."""
    t0 = course_times(1)[0]
    total = np.zeros((draws, len(EPOCH), 3))
    for course, n in zip(courses, n_trials):
        i = np.round((np.array([onset(k) for k in range(n)])[:, None] + EPOCH - t0) / 0.2).astype(int)
        ok = (i >= 0) & (i < len(course))
        for d, shift in enumerate(rng.integers(len(course), size=draws)):
            y = course[(i - shift) % len(course)]
            total[d] += (y * ok[..., None]).sum(0) / ok.sum(0)[:, None]
    return total / len(courses)


def bootstrap_means(y, rng, draws):
    """Means of y (participants, ...) over participants drawn with replacement: (draws, ...)."""
    weights = rng.multinomial(len(y), np.full(len(y), 1 / len(y)), size=draws) / len(y)
    return np.tensordot(weights, y, 1)


def ranksum_p(a, b):''')
rep('import urllib.request\n','import urllib.request\nimport zlib\n')
rep('''def analyse_all(''','''def random_removal(args):
    """40 Hz PLV (draws, stimulus/rest, sets), main filter, after subtracting as many ICs as `rejected`
    does, chosen at random: what the loss of rank alone does to the PLV."""
    rec, good, seeds = args
    stim, rest = intervals(rec)
    n, out = len(rec["rv"]), []
    for seed in seeds:
        keep = np.sort(np.random.default_rng([seed, rec["s"]]).permutation(n)[:good["rejected"].sum()])
        x = zscore(rec["winv"][:, keep] @ (rec["weights"][keep] @ rec["x"].astype(float)), axis=1)
        u = site_phase(transform(x, rec["labels"]), 40.0, MAIN_FILTER, STEP)
        out.append([plv20(u, stim, STIM_S, STEP).mean(0), plv20(u, rest, REST_S, STEP).mean(0)])
    return np.array(out)


def random_removal_all(recs, good, seeds, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return np.array(list(pool.map(random_removal, [(r, k, seeds) for r, k in zip(recs, good)])))


def analyse_all(''')
rep('''def density(points''','''def source_profile(recs, results, keep, vox, region, net_vox, net):
    """One row per IC: its weight in the parietal lobe and its mean density in the six named regions,
    the rest of the cortex, the default network and the other networks. Densities add up over ICs,
    so any selection's ratios follow from these rows."""
    cortex = ((region < 7000) | (region // 1000 == 8)) & ~np.isin(region, NOT_CORTEX)
    six = np.isin(region, sum(NAMED.values(), ()))
    nearest, rows = cKDTree(vox), []
    for rec, res in zip(recs, results):
        for i in range(len(rec["rv"])) if keep is None else np.nonzero(res["good"][keep])[0]:
            p = rec["pos"][i]
            w = np.full(len(p), 1 / len(p))
            d, dn = density(vox, p, w), density(net_vox, p, w)
            rows.append({"s": rec["s"], "ic": i, "parietal": w[region[nearest.query(p)[1]] // 1000 == 6].sum(),
                         "six": d[six].mean(), "rest": d[cortex & ~six].mean(),
                         "dmn": dn[net == 7].mean(), "other": dn[net < 7].mean()})
    return pd.DataFrame(rows)


def density(points''')
open(p,'w').write(t)
E
python3 $TMPDIR/w/edit_g.py
cd $TMPDIR/w; cat > cache.py <<'E'
import os
for n in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[n]="1"
import sys,time,pickle; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g, numpy as np
if __name__=="__main__":
    t=time.time(); recs=pickle.load(open('recs.pkl','rb')); S=g.head_model()
    good=[g.good_ics(r,S) for r in recs]; k=[i for i,r in enumerate(recs) if r['s'] in g.INCLUDED]
    recs=[recs[i] for i in k]; good=[good[i] for i in k]
    res=g.analyse_all(recs,good,False); pickle.dump(res,open('res.pkl','wb')); print(time.time()-t)
    t=time.time(); R=g.random_removal_all(recs,good,g.claim_seeds("fig2b-p2p-increase")); np.save('rr.npy',R); print(R.shape,time.time()-t)
    _,names,_=g.atlases()
    print({c:names[c] for c in g.SUPERIOR_FRONTAL_WIDE})
E
./v/bin/python cache.py; grep -n -i "identical" paper/*.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit_nb.py <<'E'
import nbformat, sys
p='entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb'
nb=nbformat.read(p,4)
C=nb.cells
def tag(name): 
    r=[c for c in C if name in c.metadata.get('tags',[])]; assert len(r)==1,(name,len(r)); return r[0]
def rep(c,a,b):
    assert c.source.count(a)==1,(c.source.count(a),a); c.source=c.source.replace(a,b)
def find(s):
    r=[c for c in C if s in c.source and c.cell_type=='code']; assert len(r)==1,(s,len(r)); return r[0]
def after(c,*new):
    i=C.index(c)
    for k,n in enumerate(new): C.insert(i+1+k,n)
def code(src,t):
    c=nbformat.v4.new_code_cell(src.strip('\n')); c.metadata['tags']=[t]; return c
md=lambda s: nbformat.v4.new_markdown_cell(s.strip('\n'))

# --- finding cell: all 35 files
c=tag('finding-dipoles-not-rejected')
i=c.source.index('for s in (2, 7, 31):')
c.source=c.source[:i]+'''print("\\nsub, ICs, rank of the signals, largest error when all ICs are summed (as a share of the signals' SD), ICs with two dipoles, dipoles at 0 0 0:")
worst = 0
for r in g.load_all(files):
    x = r["x"].astype(float)
    error = np.abs(r["winv"] @ (r["weights"] @ x) - x).max() / x.std()
    rank = np.linalg.matrix_rank(np.cov(x), tol=1e-6 * np.cov(x).trace())
    pairs = [p for p in r["pos"] if len(p) == 2]
    mirrored = all(np.allclose(a * [-1, 1, 1], b, atol=0.01) for a, b in pairs)
    zeros = sum(int((np.abs(p).sum(1) == 0).sum()) for p in r["pos"])
    worst = max(worst, error)
    print(f"{r['s']:3d} {len(r['rv']):3d} {rank:3d} {error:.0e} {len(pairs):2d}{' (mirror pairs)' if pairs and mirrored else ' (not all mirror pairs)' if pairs else ''} {zeros}")
print(f"largest error in any file: {worst:.1e} of the SD")'''

# --- verdicts
c=find('def verdicts(')
i=c.source.index('def verdicts(')
c.source=c.source[:i]+'''BY_FILTER = {}
def verdicts(table, main, claim=None):
    """Counts of the outcome over the readings of the claims file; the main one is row `main`.

    Power in dB is a variant in the claims file (O2) and `rejected_rv` one of this entry. Neither is
    counted as a reading, for any claim; the dB rows are counted apart."""
    named = table[table.cleaning.isin(NAMED_CLEANINGS)] if "cleaning" in table else table
    scale = next((named[k].astype(str) for k in ("scale", "ES", "average of") if k in named), pd.Series("", index=named.index))
    dB = scale.str.contains("dB")
    print("\\nmain reading:", table.outcome.loc[main], "; over the", int((~dB).sum()), "readings of the claims file:", named[~dB].outcome.value_counts().to_dict(),
          f"; over the {int(dB.sum())} dB variants: {named[dB].outcome.value_counts().to_dict()}" if dB.any() else "")
    if claim:                                       # the other choices (first row of each pair) as in the main reading
        BY_FILTER[claim] = named.groupby(["cleaning", "filter"], sort=False).outcome.first()'''
for cl in ["fig2b-rest-f2p-highest","fig2b-f2p-increase","fig2b-p2p-increase","fig2b-f2f-no-increase","fig2c-order-of-enhancement","fig2c-only-40hz","fig2c-rest-f2p-all-bins","fig2c-theta-alpha-peaks","fig4a-f2p-highest-throughout","fig4a-no-cumulative-effect","fig4b-p2p-faster","fig4b-group-order"]:
    rep(tag('claim:'+cl),'verdicts(table, 0)',f'verdicts(table, 0, "{cl}")')
rep(tag('claim:fig4a-stimulus-above-rest-each-trial'),'verdicts(TRIALS, 0)','verdicts(TRIALS, 0, "fig4a-stimulus-above-rest-each-trial")')
rep(tag('claim:fig4b-onset-latency'),'verdicts(ONSET, 0)','verdicts(ONSET, 0, "fig4b-onset-latency")')
rep(tag('claim:fig4b-offset-decay'),'verdicts(OFFSET, 0)','verdicts(OFFSET, 0, "fig4b-offset-decay")')
for cl in ("fig2d-er-f2p-correlation","fig2d-er-p2p-correlation"):
    rep(tag('claim:'+cl),'verdicts(table[table.scale == "linear"], 0)',f'verdicts(table, 0, "{cl}")')
rep(tag('claim:fig2d-er-f2f-no-correlation'),'verdicts(table, 0)','verdicts(table, 0, "fig2d-er-f2f-no-correlation")')
rep(tag('claim:fig4b-f2f-separates-ad'),'"outcome"}), 0)','"outcome"}), 0, "fig4b-f2f-separates-ad" if r == "a" else None)')
rep(tag('claim:fig4b-f2p-p2p-separate-mci'),'"outcome"}), 0)','"outcome"}), 0, "fig4b-f2p-p2p-separate-mci" if r == "a" else None)')

# --- ES ceiling, O2 b
c=tag('claim:fig1c-es-variability')
rep(c,'''    n1, n2 =''','''    top = {"a": 80 / np.sqrt(81), "b": 160 / np.sqrt(161)}[reading[0]]       # largest z-score of one sample among n is (n - 1)/sqrt(n)
    n1, n2 =''')
rep(c,'''"above twice the mean": n2,''','''"above twice the mean": n2, "twice the mean": 2 * s.mean(), "largest possible": top,''')
c.source+='''
capped = table[(table["twice the mean"] > table["largest possible"]) & table.cleaning.isin(NAMED_CLEANINGS)]
print("rows where twice the mean is more than an ES can be, so that part of the rule cannot be met:", (capped.cleaning + " " + capped.ES).tolist())'''
c=tag('claim:fig1c-es-fz-stimulus-vs-rest')
c.source+='''
two_a, two_b = (es("deposited", (o2, "a", "linear"), "stim")[:, FZ].mean() for o2 in "ab")
print(f"stimulus ES by spectrum: {two_a:.2f} with 20 s segments in both conditions (O2 a), {two_b:.2f} with 40 s in the stimulus and 20 s at rest (O2 b, unequal resolution)")'''

# --- rank and PLV
after(tag('plv-readings'), md('''
**What the rejection does to the PLV.** Rejecting ICs leaves 4 to 17 of them for 19 channels, so the
channels become linearly dependent, and their phases more alike for that reason alone. The next cell
sets the rest PLV against the number of ICs kept, and repeats the analysis after removing equally many
ICs chosen at random (five draws, main filter).
'''), code('''
n_all, n_kept = np.array([len(r["rv"]) for r in recs]), np.array([o["good"]["rejected"].sum() for o in res])
q0, q1 = plv("deposited", g.MAIN_FILTER, "rest"), plv("rejected", g.MAIN_FILTER, "rest")
rank_table = pd.DataFrame({"sub": [r["s"] for r in recs], "ICs": n_all, "kept": n_kept,
                           **{f"{s} {n}": v[:, k] for k, s in enumerate(g.SETS) for n, v in (("deposited", q0), ("rejected", q1))}})
print("Rest PLV at 40 Hz, main filter, by number of ICs kept")
print(rank_table.sort_values("kept").to_string(index=False, float_format="%.3f"))
for k, s in enumerate(g.SETS):
    a, b = stats.spearmanr(n_kept, q1[:, k]), stats.spearmanr(n_all - n_kept, q1[:, k] - q0[:, k])
    print(f"{s}: Spearman of ICs kept with the rest PLV after rejection {a.statistic:.2f} (p = {a.pvalue:.1e}); of ICs removed with its change {b.statistic:.2f} (p = {b.pvalue:.1e})")
drawn = g.random_removal_all(recs, [o["good"] for o in res], g.claim_seeds("fig2b-p2p-increase"))       # participants, draws, stimulus/rest, sets
print("\\nAs many ICs removed at random, five draws (the claim's seed first), against the rejection by dipole:")
for k, s in enumerate(g.SETS):
    print(f"  {s}: mean rest PLV deposited {q0[:, k].mean():.3f}, by dipole {q1[:, k].mean():.3f}, at random {np.round(drawn[:, :, 1, k].mean(0), 3).tolist()}; "
          f"t of the rise by dipole {PLV[f'{s} t'][5]:.2f}, at random {[round(float(paired(drawn[:, d, 0, k], drawn[:, d, 1, k])[0]), 2) for d in range(5)]}")
''','rank-and-plv'))

# --- sources
rep(tag('sources-setup'),'KEEP = {','''wide = np.isin(region, g.SUPERIOR_FRONTAL_WIDE)
print("superior frontal, as named by AAL:", [aal_names[c] for c in g.NAMED["superior frontal"]], "; wide variant adds", [aal_names[c] for c in g.SUPERIOR_FRONTAL_WIDE[2:]])
KEEP = {''')
rep(tag('sources-setup'),'''for k, c in g.NAMED.items()},
''','''for k, c in g.NAMED.items()},
                 "superior frontal, wide": d[wide].mean() / d[cortex].mean(), "six/rest, wide": d[six | wide].mean() / d[cortex & ~(six | wide)].mean(),
''')
after(tag('sources-setup'), md('''
**A baseline.** ICA dipoles do not fall evenly over the brain, so the numbers below need the same
numbers for ICs taken without regard to their response. The baseline is every IC counted once, and
one IC per participant picked at random among those the main reading can choose from (10,000 picks
under the claim's seed, and four more seeds).
'''), code('''
PROFILE = {name: g.source_profile(recs, res, rule, vox, region, net_vox, net) for name, rule in KEEP.items()}
print("Every IC counted once, whatever its response:")
print(pd.DataFrame([{"ICs kept": n, "ICs": len(p), "six/rest": p.six.sum() / p.rest.sum(), "DMN/rest": p.dmn.sum() / p.other.sum(), "parietal share": p.parietal.mean()}
                    for n, p in PROFILE.items()]).to_string(index=False, float_format="%.2f"))
def random_picks(claim, draws=10000):
    """Per seed: six/rest, DMN/rest and the parietal count when each participant's IC is picked at random."""
    parts = [p[["six", "rest", "dmn", "other", "parietal"]].to_numpy() for _, p in PROFILE["rejected"].groupby("s")]
    for seed in g.claim_seeds(claim):
        rng = np.random.default_rng(seed)
        total = sum(p[rng.integers(len(p), size=draws)] for p in parts)
        yield total[:, 0] / total[:, 1], total[:, 2] / total[:, 3], total[:, 4]
''','sources-baseline'))
rep(tag('claim:fig3-sources-overlap-dmn'),'verdicts(SOURCES, 0)','''verdicts(SOURCES, 0)
wider = SOURCES[["superior frontal, wide", "six/rest, wide"]]
print("with the orbital and medial superior frontal regions added: superior frontal", wider.iloc[0, 0].round(2), "of the cortical mean in the main reading; six/rest", wider.iloc[0, 1].round(2), ", over all rows", wider.iloc[:, 1].min().round(2), "to", wider.iloc[:, 1].max().round(2))
print("\\nagainst an IC picked at random in each participant (claim's seed first):")
for six_r, dmn_r, _ in random_picks("fig3-sources-overlap-dmn"):
    print(f"  six/rest {np.median(six_r):.2f} [{np.quantile(six_r, 0.025):.2f}, {np.quantile(six_r, 0.975):.2f}], share of picks at or above {SOURCES['six/rest'][0]:.2f}: {(six_r >= SOURCES['six/rest'][0] - 1e-9).mean():.4f}; "
          f"DMN/rest {np.median(dmn_r):.2f} [{np.quantile(dmn_r, 0.025):.2f}, {np.quantile(dmn_r, 0.975):.2f}], share at or below {SOURCES['DMN/rest'][0]:.2f}: {(dmn_r <= SOURCES['DMN/rest'][0] + 1e-9).mean():.4f}")''')
c=tag('claim:fig3-majority-parietal')
rep(c,'(LOBE.cleaning != "rejected_rv")]','(LOBE.cleaning != "rejected_rv") & (LOBE.scale == "linear")]')
c.source+='''
n = m["parietal"] * m["ICs"]
print(f"\\nICs in the parietal lobe when one is picked at random in each participant, against {n:.0f} (claim's seed first):")
for _, _, count in random_picks("fig3-majority-parietal"):
    print(f"  median {np.median(count):.1f} [{np.quantile(count, 0.025):.1f}, {np.quantile(count, 0.975):.1f}], share of picks with {n:.0f} or more: {(count >= n - 1e-9).mean():.4f}")'''

# --- time courses: chance and bootstrap
after(tag('onset-locked'), md('''
**How much the times can tell.** Two references for the next three claims, both with the main reading.
*Chance*: each participant's time course is rotated by a random amount before averaging, which keeps
its noise and removes its tie to the stimulus. *Bootstrap*: the participants are drawn again with
replacement. Each uses 1,000 draws under the claim's seed and under four more. They do not decide an
outcome.
'''), code('''
def judge(m):
    """The measures and outcomes of the three timing claims for one group mean course (epoch, sets)."""
    on = {r: [g.time_to_maximum(m[:, k], r) for k in (1, 2)] for r in "ab"}
    off = {r: [g.time_to_return(m[:, k], r) for k in (1, 2)] for r in "ab"}
    n = max(int(abs(a - 5) <= 1 + 1e-9) + int(abs(b - 4) <= 1 + 1e-9) for a, b in on.values())
    under = {r: a[0] and b[0] for r, (a, b) in off.items()}
    hit = any(under[r] and abs(off[r][0][2] - 10) <= 1 + 1e-9 and abs(off[r][1][2] - 5) <= 1 + 1e-9 for r in "ab")
    faster = int(on["a"][1] < on["a"][0]) + int(off["a"][1][2] < off["a"][0][2])
    before, after = (T >= -8) & (T <= 0), T > 40
    return {"rise F2P (a)": on["a"][0], "rise P2P (a)": on["a"][1], "rise F2P (b)": on["b"][0], "rise P2P (b)": on["b"][1],
            "return F2P (a)": off["a"][0][2], "return P2P (a)": off["a"][1][2],
            "dip F2P": m[before, 1].mean() - m[after, 1].min(), "dip P2P": m[before, 2].mean() - m[after, 2].min(), "undershoot in both": any(under.values()),
            "onset": ["not", "partial", "reproduced"][n], "offset": "reproduced" if hit else "partial" if any(under.values()) else "not",
            "faster": ["not", "partial", "reproduced"][faster]}
OBSERVED = judge(LOCKED[MAIN4].mean(0))
print("main reading:", {k: round(float(v), 3) if isinstance(v, float) else v for k, v in OBSERVED.items()})
def references(claim, draws=1000):
    """[(chance, bootstrap)] tables of `judge`, one pair per seed."""
    out = []
    for seed in g.claim_seeds(claim):
        rng = np.random.default_rng(seed)
        null = g.shifted_onset_locked(course(*MAIN), [o["n_stim"] for o in res], rng, draws)
        boot = g.bootstrap_means(LOCKED[MAIN4], rng, draws)
        out.append(tuple(pd.DataFrame([judge(m) for m in y]) for y in (null, boot)))
    return out
def report(pairs, times, verdict):
    for label, k in (("chance", 0), ("bootstrap", 1)):
        print(f"\\n{label}, median [2.5%, 97.5%] in s, claim's seed; medians under the five seeds; share with no such time")
        for c in times:
            v = pairs[0][k][c]
            print(f"  {c}: {v.median():.1f} [{v.quantile(0.025):.1f}, {v.quantile(0.975):.1f}]; {[round(float(p[k][c].median()), 1) for p in pairs]}; {v.isna().mean():.3f}")
        print("  share of draws by outcome:", {o: [round(float((p[k][verdict] == o).mean()), 3) for p in pairs] for o in ("reproduced", "partial", "not")})
''','timing-references'))
tag('claim:fig4b-onset-latency').source+='''
report(references("fig4b-onset-latency"), ["rise F2P (a)", "rise P2P (a)", "rise F2P (b)", "rise P2P (b)"], "onset")'''
tag('claim:fig4b-offset-decay').source+='''
pairs = references("fig4b-offset-decay")
report(pairs, ["return F2P (a)", "return P2P (a)"], "offset")
print("\\nchance, undershoot in both sets, share of draws under the five seeds:", [round(float(p[0]["undershoot in both"].mean()), 3) for p in pairs])
for s in ("F2P", "P2P"):
    print(f"depth below the level before onset, {s}: {OBSERVED['dip ' + s]:.4f}; chance median {pairs[0][0]['dip ' + s].median():.4f}; share of chance draws at least as deep {[round(float((p[0]['dip ' + s] >= OBSERVED['dip ' + s]).mean()), 3) for p in pairs]}")'''
tag('claim:fig4b-p2p-faster').source+='''
pairs = references("fig4b-p2p-faster")
report(pairs, [], "faster")
for label, k in (("chance", 0), ("bootstrap", 1)):
    print(f"{label}: share of draws with P2P sooner, rise {[round(float((p[k]['rise P2P (a)'] < p[k]['rise F2P (a)']).mean()), 3) for p in pairs]}, return {[round(float((p[k]['return P2P (a)'] < p[k]['return F2P (a)']).mean()), 3) for p in pairs]}")
for name, a, b in (("rise", "rise P2P (a)", "rise F2P (a)"), ("return", "return P2P (a)", "return F2P (a)")):
    v = pairs[0][1][a] - pairs[0][1][b]
    print(f"bootstrap, P2P minus F2P, {name}: median {v.median():.1f} s [{v.quantile(0.025):.1f}, {v.quantile(0.975):.1f}]")'''

# --- further checks before the summary
i=[k for k,c in enumerate(C) if c.source.startswith('## Summary')][0]
C[i:i]=[md('''
## How far the outcomes depend on the filter and the cleaning

Each phase locking claim under every filter of O4, for the deposited signals and after the rejection of
bad dipoles, with every other choice as in the main reading. The second table sets the statistics of
each combination beside those the paper prints.
'''), code('''
short = {"reproduced": "yes", "partial": "part", "not": "no"}
by = pd.DataFrame({c: v.map(short) for c, v in BY_FILTER.items()}).T
by = by.reindex(columns=pd.MultiIndex.from_product([NAMED_CLEANINGS, g.FILTERS]))
print("yes: reproduced, part: partially reproduced, no: not reproduced. First column: main reading. fig4b separation claims: reading (a)")
print(by.to_string())
print("\\nclaims with the same outcome in all ten columns:", int((by.nunique(axis=1) == 1).sum()), "of", len(by), "; counts per column:")
print(pd.DataFrame({c: by[c].value_counts() for c in by}).reindex(["yes", "part", "no"]).fillna(0).astype(int).to_string())

printed = {"F2F t": 1.3039, "F2P t": 4.8957, "P2P t": 3.5254, "F2P>P2P t": 8.9443, "F2P>F2F t": 5.8607, "r F2F": 0.247, "r F2P": 0.894, "r P2P": 0.595}
close = PLV.merge(CORR[CORR.ES == ES_NAMES[g.MAIN_ES]], on=["cleaning", "filter"])
close = close[close.cleaning.isin(NAMED_CLEANINGS)]
print("\\n", pd.concat([pd.DataFrame([{"cleaning": "paper", "filter": "", **printed}]), close[["cleaning", "filter", *printed]]]).to_string(index=False, float_format="%.3f"))
for name, keys in (("t, stimulus against rest", list(printed)[:3]), ("t, between sets at rest", list(printed)[3:5]), ("r", list(printed)[5:])):
    gap = sum((close[k] - printed[k]).abs() for k in keys) / len(keys)
    print(f"mean distance from the paper, {name}:", {f"{a} {b}": round(float(v), 3) for a, b, v in zip(close.cleaning, close["filter"], gap)})
''','by-filter'), md('''
## Do the irregularities of the dataset matter?

The ASR cutoff differs between participants, and for some recordings the clock of the events was not
established one by one. The next cell asks whether the main measures go with either.
'''), code('''
cutoff = np.array([r["asr_cutoff"][-1] for r in recs])
er = (es("deposited", g.MAIN_ES, "stim") - es("deposited", g.MAIN_ES, "rest"))[:, FZ]
rise, level = plv(*MAIN, "stim") - plv(*MAIN, "rest"), LOCKED[MAIN4][:, (T > 0) & (T <= 40)].mean(1)
measures = {"ER at Fz": er, "F2P rise": rise[:, 1], "P2P rise": rise[:, 2], **{f"{s} PLV in the stimulus": level[:, k] for k, s in enumerate(g.SETS)}}
print("ASR cutoff by group, mean:", {n: round(float(cutoff[k].mean()), 2) for n, k in who.items()}, f"; Kruskal-Wallis p = {stats.kruskal(*[cutoff[k] for k in who.values()]).pvalue:.3f}")
print("Mean by ASR cutoff, and Spearman correlation with it over 33 participants")
for name, v in measures.items():
    rho = stats.spearmanr(cutoff, v)
    print(f"  {name}:", {float(c): round(float(v[cutoff == c].mean()), 3) for c in np.unique(cutoff)}, f"rho = {rho.statistic:.2f}, p = {rho.pvalue:.3f}")
print("  participants per cutoff:", {float(c): int((cutoff == c).sum()) for c in np.unique(cutoff)})

shown = np.array([abs(b) <= 3 for s, b in zip(g.SUBJECTS, best) if s in g.INCLUDED])
print(f"\\nClock shown for {shown.sum()} of the 33 recordings and not for {(~shown).sum()}. Mean ER at Fz {er[shown].mean():.2f} and {er[~shown].mean():.2f}, rank-sum p = {stats.mannwhitneyu(er[shown], er[~shown]).pvalue:.1e}")
for label, k in (("shown", shown), ("not shown", ~shown)):
    print(f"  clock {label}: " + "; ".join(f"{s} rise {rise[k, j].mean():.4f}, t({k.sum() - 1}) = {stats.ttest_1samp(rise[k, j], 0).statistic:.2f}, p = {stats.ttest_1samp(rise[k, j], 0).pvalue:.3f}" for j, s in enumerate(g.SETS))
          + f"; ES at Fz above rest t = {stats.ttest_1samp(er[k], 0).statistic:.2f}, p = {stats.ttest_1samp(er[k], 0).pvalue:.4f}")
''','irregularities')]
for c in C:
    if c.cell_type=='code': c.outputs=[]; c.execution_count=None
nbformat.validate(nb)
nbformat.write(nb,sys.argv[1])
E
cd $TMPDIR/w && python3 edit_nb.py new.ipynb
cat > dev.py <<'E'
# run the notebook's code with cached inputs; spectrum cells skipped
import os
for n in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[n]="1"
import sys,json,pickle,time; sys.path.insert(0,'entries/lahijanian-2024')
import matplotlib; matplotlib.use('Agg')
import warnings; warnings.filterwarnings('ignore',message='.*non-interactive.*')
if __name__=="__main__":
    nb=json.load(open('new.ipynb')); G={'__name__':'nb'}
    quiet='versions finding-group-label finding-rest-and-raw-missing finding-units finding-lowpass-45hz finding-preprocessing-differs claim:fig2c-only-40hz claim:fig2c-rest-f2p-all-bins claim:fig2c-theta-alpha-peaks'.split()
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        t=(c['metadata'].get('tags') or [''])[0]; s=''.join(c['source'])
        if t in quiet: continue
        if 'recs = g.load_all(files)' in s: s=s.replace('g.load_all(files)','__import__("pickle").load(open("recs.pkl","rb"))')
        if 'res = g.analyse_all' in s: s=s.replace('g.analyse_all(recs, [good[k] for k in keep])','__import__("pickle").load(open("res.pkl","rb"))')
        print(f'\n##### [{i}] {t}'); t0=time.time()
        exec(compile(s,f'cell{i}','exec'),G)
        print(f'--- {time.time()-t0:.1f} s',flush=True)
E
time ./v/bin/python dev.py > dev.txt 2> dev.err; tail -5 dev.err; grep -n '^#####\|^---' dev.txt | paste - - | awk '{print}' | grep -v ' 0\.[0-9] s'
```

```
real	3m26.270s
user	3m11.419s
sys	0m3.045s
2:##### [1] 	4:--- 2.1 s
64:##### [6] finding-dipoles-not-rejected	106:--- 27.1 s
108:##### [14] 	110:--- 2.2 s
112:##### [15] sanity	123:--- 1.4 s
303:##### [35] rank-and-plv	347:--- 4.6 s
581:##### [72] sources-setup	585:--- 113.9 s
587:##### [74] sources-baseline	593:--- 10.9 s
818:##### [97] claim:fig4b-onset-latency	899:--- 13.1 s
901:##### [100] claim:fig4b-offset-decay	983:--- 13.1 s
985:##### [103] claim:fig4b-p2p-faster	1061:--- 13.5 s
Shell cwd was reset to
```

**Agent**

Everything runs. The slowest part is recomputing source densities for each of the 72 selections. Densities add up over ICs, so I'll compute them once per IC and check the numbers stay identical.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cp dev.txt dev_old.txt
cat > e2.py <<'E'
p='entries/lahijanian-2024/gamma40.py'
t=open(p).read()
i=t.index('def source_profile('); j=t.index('def density(points')
t=t[:i]+'''def source_profile(recs, vox, region, net_vox, net):
    """One row per IC (index: participant, IC): its weight in each lobe, in the parietal lobe without
    the postcentral gyrus and paracentral lobule, and its mean density in each part of the brain.

    Densities add up over ICs, so any selection's densities are weighted sums of these rows."""
    cortex = ((region < 7000) | (region // 1000 == 8)) & ~np.isin(region, NOT_CORTEX)
    six, wide = np.isin(region, sum(NAMED.values(), ())), np.isin(region, SUPERIOR_FRONTAL_WIDE)
    parts = {"six": six, "rest": cortex & ~six, "cortex": cortex, "wide": wide, "six+wide": six | wide,
             "rest-wide": cortex & ~(six | wide), **{k: np.isin(region, c) for k, c in NAMED.items()}}
    nets = {"dmn": net == 7, "other": net < 7}
    nearest, rows = cKDTree(vox), {}
    for rec in recs:
        for i, p in enumerate(rec["pos"]):
            w = np.full(len(p), 1 / len(p))
            d, dn, at = density(vox, p, w), density(net_vox, p, w), region[nearest.query(p)[1]]
            rows[rec["s"], i] = {
                **{k: d[v].mean() for k, v in parts.items()}, **{k: dn[v].mean() for k, v in nets.items()},
                **{f"lobe {n}": w[at // 1000 == k].sum() for k, n in LOBES.items()},
                "strict parietal": w[(at // 1000 == 6) & ~np.isin(at, (6001, 6002, 6401, 6402))].sum()}
    return pd.DataFrame.from_dict(rows, orient="index")


'''+t[j:]
open(p,'w').write(t)

q='edit_nb.py'; s=open(q).read()
i=s.index("rep(tag('sources-setup'),'KEEP = {'"); j=s.index("rep(tag('claim:fig3-sources-overlap-dmn')")
s=s[:i]+"""c=tag('sources-setup')
i=c.source.index('cortex = ((region'); c.source=c.source[:i]+'''print("superior frontal, as named by AAL:", [aal_names[c] for c in g.NAMED["superior frontal"]], "; the wide variant adds", [aal_names[c] for c in g.SUPERIOR_FRONTAL_WIDE[2:]])
PARTS = g.source_profile(recs, vox, region, net_vox, net)       # per IC: mean density in each part of the brain, and lobe
lobes = [c for c in PARTS if c.startswith("lobe ")]
KEEP = {"rejected": "rejected", "rejected_rv": "rejected_rv", "all ICs": None}
rows, lobe_rows = [], []
for (name, keep_rule), reading, rule in product(KEEP.items(), g.ES_READINGS, "abc"):
    _, w, owner = g.select_sources(recs, res, reading, rule, keep_rule)
    w = pd.Series(w).groupby(pd.MultiIndex.from_tuples(owner)).sum()              # per IC, its dipoles together
    d = PARTS.loc[w.index].mul(w, axis=0).sum()
    base = {"cleaning": {"all ICs": "deposited"}.get(name, name), "ICs kept": name, "ES": ES_NAMES[reading], "scale": reading[2], "O9": rule, "ICs": len(w)}
    a, b = d["six"] / d["rest"], d["dmn"] / d["other"]
    rows.append({**base, "six/rest": a, "DMN/rest": b, **{k: d[k] / d["cortex"] for k in g.NAMED},
                 "superior frontal, wide": d["wide"] / d["cortex"], "six/rest, wide": d["six+wide"] / d["rest-wide"],
                 "outcome": ["not", "partial", "reproduced"][int(a > 1) + int(b > 1)]})
    share = (d[lobes] / w.sum()).rename(lambda c: c[5:]).sort_index()
    lobe_rows.append({**base, **share.round(3).to_dict(), "parietal without postcentral and paracentral": d["strict parietal"] / w.sum(),
                      "outcome": "reproduced" if share["parietal"] > 0.5 or share.idxmax() == "parietal" else "not"})
SOURCES, LOBE = pd.DataFrame(rows), pd.DataFrame(lobe_rows)'''
after(tag('sources-setup'), md('''
**A baseline.** ICA dipoles do not fall evenly over the brain, so the numbers below need the same
numbers for ICs taken without regard to their response. The baseline is every IC counted once, and
one IC per participant picked at random among those the main reading can choose from (10,000 picks
under the claim's seed, and four more seeds).
'''), code('''
def kept_ics(rule):
    return pd.MultiIndex.from_tuples([(r["s"], i) for r, o in zip(recs, res) for i in range(len(r["rv"])) if rule is None or o["good"][rule][i]])
print("Every IC counted once, whatever its response:")
print(pd.DataFrame([{"ICs kept": n, "ICs": len(p), "six/rest": p["six"].sum() / p["rest"].sum(), "DMN/rest": p["dmn"].sum() / p["other"].sum(), **{k[5:]: p[k].mean() for k in lobes}}
                    for n, p in ((n, PARTS.loc[kept_ics(rule)]) for n, rule in KEEP.items())]).to_string(index=False, float_format="%.2f"))
def random_picks(claim, draws=10000):
    '''+"'''"+'''+"'''"+'''
'''.replace("'''"+'''+"'''"+"'''",'"""Per seed: six/rest, DMN/rest and the parietal count when each participant\\'s IC is picked at random."""')+'''    parts = [p[["six", "rest", "dmn", "other", "lobe parietal"]].to_numpy() for _, p in PARTS.loc[kept_ics("rejected")].groupby(level=0)]
    for seed in g.claim_seeds(claim):
        rng = np.random.default_rng(seed)
        total = sum(p[rng.integers(len(p), size=draws)] for p in parts)
        yield total[:, 0] / total[:, 1], total[:, 2] / total[:, 3], total[:, 4]
''','sources-baseline'))
"""+s[j:]
# simplify the awkward docstring splice
import re
k=s.index("def random_picks"); l=s.index("    parts = [p[[",k)
s=s[:k]+'''def random_picks(claim, draws=10000):
    # per seed: six/rest, DMN/rest and the parietal count when each participant's IC is picked at random
'''+s[l:]
s=s.replace('''worst = 0
for r in g.load_all(files):
    x =''','''worst = 0
for r in heads:
    x =''').replace("c=tag('finding-dipoles-not-rejected')\n","c=tag('finding-dipoles-not-rejected')\nrep(c,'heads = g.load_all(files, samples=False)','heads = g.load_all(files)')\n")
open(q,'w').write(s)
E
python3 e2.py && python3 edit_nb.py new.ipynb && (time ./v/bin/python dev.py > dev.txt 2> dev.err); tail -5 dev.err; grep -n '^#####\|^---' dev.txt | paste - - | grep -v ' 0\.[0-9] s'; diff <(grep -v '^---' dev_old.txt) <(grep -v '^---' dev.txt) | head -60
```

```
File "/tmp/claude-1001/w/e2.py", line 63
    '''.replace("'''"+'''+"'''"+"'''",'"""Per seed: six/rest, DMN/rest and the parietal count when each participant\\'s IC is picked at random."""')+'''    parts = [p[["six", "rest", "dmn", "other", "lobe parietal"]].to_numpy() for _, p in PARTS.loc[kept_ics("rejected")].groupby(level=0)]
                                          ^^^
SyntaxError: invalid syntax
2:##### [1] 	4:--- 2.1 s
64:##### [6] finding-dipoles-not-rejected	106:--- 27.1 s
108:##### [14] 	110:--- 2.2 s
112:##### [15] sanity	123:--- 1.4 s
303:##### [35] rank-and-plv	347:--- 4.6 s
581:##### [72] sources-setup	585:--- 113.9 s
587:##### [74] sources-baseline	593:--- 10.9 s
818:##### [97] claim:fig4b-onset-latency	899:--- 13.1 s
901:##### [100] claim:fig4b-offset-decay	983:--- 13.1 s
985:##### [103] claim:fig4b-p2p-faster	1061:--- 13.5 s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w
python3 - <<'E'
s=open('e2.py').read()
a=s.index("def random_picks(claim, draws=10000):\n")+len("def random_picks(claim, draws=10000):\n")
b=s.index("    parts = [p[[")
s=s[:a]+"    # per seed: six/rest, DMN/rest and the parietal count when each participant's IC is picked at random\n"+s[b:]
a=s.index("# simplify the awkward"); b=s.index("s=s.replace('''worst = 0")
s=s[:a]+s[b:]
open('e2.py','w').write(s)
E
python3 e2.py && python3 edit_nb.py new.ipynb && (time ./v/bin/python dev.py > dev.txt 2> dev.err); tail -5 dev.err; grep -n '^#####\|^---' dev.txt | paste - - | grep -v ' 0\.[0-9] s'; diff <(grep -v '^---' dev_old.txt) <(grep -v '^---' dev.txt) | head -60
```

```
real	1m17.224s
user	1m12.795s
sys	0m2.727s
2:##### [1] 	4:--- 1.6 s
54:##### [4] sanity	62:--- 1.0 s
64:##### [6] finding-dipoles-not-rejected	106:--- 17.3 s
108:##### [14] 	110:--- 2.0 s
112:##### [15] sanity	123:--- 1.5 s
303:##### [35] rank-and-plv	347:--- 4.9 s
581:##### [72] sources-setup	585:--- 6.4 s
818:##### [97] claim:fig4b-onset-latency	899:--- 13.2 s
901:##### [100] claim:fig4b-offset-decay	983:--- 13.2 s
985:##### [103] claim:fig4b-p2p-faster	1061:--- 13.2 s
561c561
< superior frontal, as named by AAL: ['Frontal_Sup_L', 'Frontal_Sup_R'] ; wide variant adds ['Frontal_Sup_Orb_L', 'Frontal_Sup_Orb_R', 'Frontal_Sup_Medial_L', 'Frontal_Sup_Medial_R', 'Frontal_Med_Orb_L', 'Frontal_Med_Orb_R']
---
> superior frontal, as named by AAL: ['Frontal_Sup_L', 'Frontal_Sup_R'] ; the wide variant adds ['Frontal_Sup_Orb_L', 'Frontal_Sup_Orb_R', 'Frontal_Sup_Medial_L', 'Frontal_Sup_Medial_R', 'Frontal_Med_Orb_L', 'Frontal_Med_Orb_R']
565,568c565,568
<    ICs kept  ICs  six/rest  DMN/rest  parietal share
<    rejected  355      1.22      0.94            0.24
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '64,107p;112,123p;303,347p' dev.txt; grep -n "main reading\|dB variants" dev.txt | cut -c1-260; sed -n '/claim:fig1c-es-variab/,/^---/p;/claim:fig1c-es-fz/,/^---/p' dev.txt | tail -n 8
```

```
##### [6] finding-dipoles-not-rejected
README: dipole fitting; rejecting bad dipoles (sources) for further cleaning the data
ICs with residual variance of 15% or more, per participant: {1: 4, 2: 7, 3: 5, 4: 4, 5: 3, 6: 4, 7: 13, 8: 0, 9: 7, 10: 6, 11: 5, 12: 2, 13: 1, 14: 2, 15: 6, 16: 1, 17: 1, 18: 5, 19: 4, 20: 1, 21: 5, 22: 4, 23: 5, 24: 9, 25: 2, 26: 2, 27: 2, 28: 4, 29: 3, 30: 6, 31: 5, 32: 3, 33: 10, 34: 8, 35: 3}
largest residual variance: 0.57 ; histories with a step that subtracts ICs: 0

sub, ICs, rank of the signals, largest error when all ICs are summed (as a share of the signals' SD), ICs with two dipoles, dipoles at 0 0 0:
  1  17  17 1e-07  6 (mirror pairs) 0
  2  15  15 2e-07  1 (mirror pairs) 0
  3  17  17 1e-07  2 (mirror pairs) 0
  4  18  18 4e-08  2 (mirror pairs) 0
  5  17  17 2e-07  2 (mirror pairs) 0
  6  18  18 4e-08  1 (mirror pairs) 0
  7  18  18 4e-08  6 (mirror pairs) 0
  8  18  18 4e-08  0 0
  9  18  18 5e-08  2 (mirror pairs) 0
 10  17  17 2e-07  3 (mirror pairs) 0
 11  17  17 2e-07  2 (mirror pairs) 0
 12  17  17 2e-07  2 (mirror pairs) 0
 13  17  17 2e-07  1 (mirror pairs) 0
 14  18  18 4e-08  0 0
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '581,594p' dev.txt; awk '/claim:fig3-sources/{f=1} /course-setup/{f=0} f' dev.txt | grep -v "^ *rejected\|^ *all ICs"; for t in timing-references claim:fig4b-onset claim:fig4b-offset claim:fig4b-p2p-faster; do echo "== $t"; awk -v t="$t" '/^#####/{f=index($0,t)>0} f' dev.txt | grep -v "^ *deposited\|^ *rejected"; done; awk '/by-filter/{f=1} f' dev.txt
```

```
##### [72] sources-setup
AAL regions: 116 ; network map labels: [1, 2, 3, 4, 5, 6, 7] (7 is the default network)
labels at the posterior cingulate (-5, -52, 28): Cingulum_Post_L 7 ; at the calcarine cortex (8, -88, 2): Calcarine_R 1
superior frontal, as named by AAL: ['Frontal_Sup_L', 'Frontal_Sup_R'] ; the wide variant adds ['Frontal_Sup_Orb_L', 'Frontal_Sup_Orb_R', 'Frontal_Sup_Medial_L', 'Frontal_Sup_Medial_R', 'Frontal_Med_Orb_L', 'Frontal_Med_Orb_R']
--- 6.4 s

##### [74] sources-baseline
Every IC counted once, whatever its response:
   ICs kept  ICs  six/rest  DMN/rest  frontal  insula  limbic  occipital  parietal  subcortical  temporal  cerebellum
   rejected  355      1.22      0.94     0.37    0.01    0.04       0.14      0.24         0.04      0.13        0.05
rejected_rv  437      1.19      0.99     0.36    0.01    0.03       0.13      0.21         0.03      0.17        0.05
    all ICs  584      1.19      1.03     0.41    0.01    0.03       0.11      0.21         0.02      0.16        0.04
--- 0.0 s

##### [76] claim:fig3-sources-overlap-dmn
Mean density in the six named regions over the rest of the cortex, inside the default network over the other networks,
and in each named region over the whole cortex (33 participants)
   ICs kept             ES O9  ICs  six/rest  DMN/rest  superior parietal  inferior parietal  precuneus  supramarginal  superior frontal  superior temporal  superior frontal, wide  six/rest, wide outcome

range over all 72 rows, dB included: six/rest 1.17 to 1.8 ; DMN/rest 0.73 to 0.99
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cp entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb $TMPDIR/w/orig.ipynb; cp $TMPDIR/w/new.ipynb entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb; date -u; time python tools/entry.py run entries/lahijanian-2024 2>&1 | tail -8; date -u
```

```
Wed Dec 30 10:38:07 UTC 2026
Installed kernelspec registry-lahijanian-2024 in executed/lahijanian-2024/.venv/share/jupyter/kernels/registry-lahijanian-2024
pass  reproduce_lahijanian_2024.ipynb  (516 s)

real	8m42.730s
user	24m35.765s
sys	0m30.824s
Wed Dec 30 10:46:50 UTC 2026
```

**Agent**

The full run passes in 8.6 minutes. Before the final run I'll check whether the spectrum loop, its slowest part, can be sped up without changing any numbers.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof.py <<'E'
import os
for n in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[n]="1"
import sys,time,pickle; sys.path.insert(0,'entries/lahijanian-2024')
import gamma40 as g, numpy as np
from scipy import signal,fft
r=pickle.load(open('recs.pkl','rb'))[20]; x=g.cleaned(r,'deposited',None); sp=g.transform(x,r['labels']); st,re_=g.intervals(r)
def T(f,n=10):
    t=time.time()
    for _ in range(n): o=f()
    return (time.time()-t)/n*1e3
sos=signal.butter(2,[9.5,10.5],"bandpass",fs=250,output="sos")
print('n',sp[1],'gain',T(lambda:signal.sosfreqz(sos,fft.rfftfreq(sp[1],1/250),fs=250)),'site_phase',T(lambda:g.site_phase(sp,10.,"a.i.w1",5)))
u=g.site_phase(sp,10.,"a.i.w1",5)
print('plv',T(lambda:(g.plv20(u,st,40,5),g.plv20(u,re_,20,5))))
def fast(spectrum,centre,reading,step=1):
    half,order,both=g.FILTERS[reading]; sos=signal.butter(order,[centre-half,centre+half],"bandpass",fs=250,output="sos")
    full,n,samples=spectrum
    z=np.exp(-2j*np.pi*fft.rfftfreq(n)); gain=1
    for b0,b1,b2,a0,a1,a2 in sos: gain=gain*(b0+z*(b1+z*b2))/(a0+z*(a1+z*a2))
    return gain
print('horner',T(lambda:fast(sp,10.,"a.i.w1")), abs(fast(sp,10.,"a.i.w1")-signal.sosfreqz(sos,fft.rfftfreq(sp[1],1/250),fs=250)[1]).max())
E
./v/bin/python prof.py
```

```
n 153090 gain 3.7200450897216797 site_phase 16.286540031433105
plv 7.936072349548341
horner 2.7379989624023438 4.9421388081837865e-14
Shell cwd was reset to
```

**Agent**

No worthwhile gain there, and 8.6 minutes is within the ten-minute aim, so I'm leaving it. I still need the new spectrum outputs before writing the conclusions.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('executed/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))
for c in nb['cells']:
    t=(c['metadata'].get('tags') or [''])[0]
    if t in('claim:fig2c-only-40hz','claim:fig2c-rest-f2p-all-bins','claim:fig2c-theta-alpha-peaks','by-filter'):
        print('##',t); print(''.join(''.join(o.get('text',[])) for o in c['outputs'])[:3800])
E
sed -n 182,330p tools/entry.py | grep -n "seed\|verif\|propos\|findings" ; grep -n "0.5 Hz\|on both sides" paper/*.txt | cut -c1-500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > text.py <<'E'
import nbformat, yaml, sys
R=''
nb=nbformat.read('new.ipynb',4); C=nb.cells
def rp(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
def cell(sub,kind=None):
    r=[c for c in C if sub in c.source and (kind is None or c.cell_type==kind)]; assert len(r)==1,(len(r),sub); return r[0]
def ed(sub,a,b,kind=None): c=cell(sub,kind); c.source=rp(c.source,a,b)
# code cosmetics
ed('def report(pairs','''        print(f"\\n{label}, median [2.5%, 97.5%] in s, claim's seed; medians under the five seeds; share with no such time")
''','''        print(f"\\n{label}" + (", median [2.5%, 97.5%] in s, claim's seed; medians under the five seeds; share with no such time" if times else ""))
''','code')
ed('drawn = g.random_removal_all','np.round(drawn[:, :, 1, k].mean(0), 3).tolist()','[round(float(v), 3) for v in drawn[:, :, 1, k].mean(0)]')
c=cell('cutoff = np.array','code'); c.source=c.source.replace('.pvalue:.3f}" for j','.pvalue:.1e}" for j').replace('.pvalue:.4f}")','.pvalue:.1e}")')
# header and method
ed('**Outside inputs.**','No random numbers are drawn anywhere.','Random numbers are drawn only for\nreferences (chance levels, a bootstrap, the removal of ICs at random), each seeded from its claim, and no\noutcome rests on them.')
ed('The counts, groups, ages','established by this check. The paper reports that not every participant responds.','established by this check. The paper reports that not every participant responds. A cell before the\nsummary compares the two sets of recordings.')
c=cell('**Main reading.**')
c.source=rp(c.source,'This choice was made before\nthe outcomes were compared. Each claim\'s first row is the main reading.','These are the\nreadings the claims file names as main, favoured or first, and it was written from the paper alone. This\nnotebook cannot itself show when a choice was made. Each claim\'s first row is the main reading.')
c.source=rp(c.source,'The spectrum over 89 centre frequencies was run for every filter on the\ndeposited signals, and with the main filter for the other cleanings.','The spectrum over 89 centre frequencies was run for every filter on the\ndeposited signals and after the rejection, and with the main filter for `rejected_rv`.\n\n**Counting readings.** Power in dB is a variant in the claims file (O2), so dB rows are shown and counted\napart, for every claim. O2 (b) sets a 40 s stimulus spectrum against a 20 s rest spectrum. The finer\nresolution raises a 40 Hz line, and with it ES, in the stimulus only, so (b) favours the stimulus. No\noutcome rests on (b) alone.')

rec=yaml.safe_load(open(R+'attempts/lahijanian-2024-01.yaml'))
O={o['claim']:o for o in rec['outcomes']}
def result(claim):
    i=[k for k,c in enumerate(C) if 'claim:'+claim in c.metadata.get('tags',[])][0]
    c=C[i+1]; assert c.source.startswith('**Result'),claim; return c
def both(claim,a,b):
    """same replacement in the conclusion and in the record's notes"""
    c=result(claim); c.source=rp(c.source,a,b); O[claim]['notes']=rp(O[claim]['notes'],a,b)
def add(claim,text):
    c=result(claim); c.source+=' '+text; n=O[claim]['notes']
    k=n.find('Question for the authors.'); O[claim]['notes']=(n[:k]+text+' '+n[k:]) if k>=0 else n+' '+text

both('fig1a-psd-peak-40hz','All eight readings agree.','All four readings agree, and so do the four dB variants.')
add('fig1c-es-fz-stimulus-vs-rest','The larger stimulus ES under O2 (b), 4.52, comes with its finer stimulus spectrum. O2 (a) uses the same resolution in both conditions.')
both('fig1c-es-variability','When ES is taken from the PSD averaged over trials (O3 b), nobody exceeds twice the mean except under one dB variant, and the claim holds only in part.','When ES is taken from the PSD averaged over trials (O3 b), the claim holds only in part in all four readings. That is forced, since twice the mean (9.58 or more on the deposited signals) is then above the largest ES possible with 81 or 161 samples (8.89 and 12.61).')
both('fig2b-p2p-increase','The rise is positive under all ten readings.','The rise is positive under all ten readings. This is a failure under one assumed filter and not a plain failure of the claim. The rejection leaves 4 to 17 ICs for 19 channels, and removing as many ICs at random gives t between -1.34 and 2.37 over five draws, so the smaller rise after rejection may come from the loss of rank as much as from the sources removed.')
both('fig2c-only-40hz','After dipole rejection the P2P rise at 40 Hz is not the largest.','After dipole rejection the P2P rise at 40 Hz is not the largest under any of the five filters. The outcome thus depends on both assumptions, and with the narrower band on the deposited signals it would be reproduced.')
both('fig2c-rest-f2p-all-bins','and in every reading run.','and in all ten readings (by at least 0.115).')
both('fig2c-theta-alpha-peaks','after dipole rejection the F2F peak is near 27 Hz and four of six peaks are in band.','after dipole rejection the F2F peak is near 27 Hz under all five, and four of six peaks are in band.')
both('fig2d-er-f2p-correlation','With the narrower passband r is 0.893.','With the narrower passband r is 0.893. Of the 40 readings 16 are within tolerance and 24 hold in part, the 20 with O3 b and four after dipole rejection.')
add('fig2d-er-p2p-correlation','The match is fragile. It is lost with ES from the averaged PSD in all but one reading, and after dipole rejection in all.')
both('fig3-sources-overlap-dmn','Both parts have the same direction in all 72 rows.','Both parts have the same direction in all 72 rows. ICA dipoles favour these regions to begin with. All ICs that pass the dipole rule, counted once, give 1.22 and 0.94. An IC picked at random in each participant reaches 1.63 in 1.9 to 2.1% of picks, so the named regions hold more of the responsive sources than that placement explains, while 0.75 or less inside the default network comes up in 6.2 to 6.5% of picks and is not clearly below chance. "Superior frontal" is AAL\'s dorsolateral region. With its orbital and medial parts added the ratio is 1.25 and the outcome the same.')
both('fig3-majority-parietal','A third of the 48 readings','Picking one IC at random in each participant gives a median of 7.5 to 8 in the parietal lobe, and 12 or more in 2.5 to 2.7% of picks, so the excess goes with the response. A third of the 24 readings')
both('fig4b-onset-latency','among them the first six trials with the main filter (5.4 and 3.2 s).','among them the first six trials with the main filter (5.4 and 3.2 s). F2P under (b) misses by one 0.2 s step. Drawing the participants again moves the first maximum over 2.6 to 6.4 s for F2P and 0.4 to 3.6 s for P2P (95%), and meets the criterion in 12 to 13% of draws. Curves not tied to the stimulus meet it in 1 to 2%, with a median first maximum of 1.6 to 1.8 s and 1.2 to 1.4 s. The failure thus rests on assumptions and on times these data fix poorly.')
both('fig4b-offset-decay','All 40 readings give an undershoot in both sets and none gives both times.','All 40 readings give an undershoot in both sets and none gives both times. The undershoot carries no evidence, though. Curves not tied to the stimulus fall below their initial level in both sets in every one of 5,000 draws, and at least as deep as here (0.0102 for F2P, 0.0137 for P2P) in 83 to 86% and 46 to 51% of them. "Partially reproduced" is what this criterion gives by chance. Over the bootstrap the return runs from 5.8 to 17.4 s for F2P and 3.2 to 19.6 s for P2P.')
both('fig4b-p2p-faster','so these data do not settle which set is faster.','so these data do not settle which set is faster. Over the bootstrap P2P rises first in 85 to 87% of draws (difference -2.1 s, 95% -5.2 to 0.4) and returns first in 45 to 50% (0.0 s, -12.4 to 12.6). By chance the outcome is partial in 52 to 55% of draws and reproduced in 21 to 24%, so it says little.')
add('fig4b-group-order','With the passband of 0.25 Hz on each side, on the deposited signals, the full order holds. After dipole rejection it holds in no set under the other four filters. The ASR cutoff does not differ between the groups (Kruskal-Wallis p = 0.58) or go with the PLV (smallest p 0.20).')
both('fig4a-f2p-highest-throughout','(at least 98.8% remain).','(at least 98.8% remain), among them the narrower band.')

# deviations
def dev(claim,a,b):
    d=O[claim]['deviations']; k=[i for i,x in enumerate(d) if a in x]; assert len(k)==1,(claim,a); d[k[0]]=rp(d[k[0]],a,b)
dev('fig2c-only-40hz','with the main filter after dipole rejection, on every fifth','after dipole rejection, on every fifth')
dev('fig2c-theta-alpha-peaks','with the main filter after dipole rejection.','after dipole rejection.')
dev('fig2c-rest-f2p-all-bins','All readings were run and agree' if False else 'Every filter was run on the deposited signals and the main filter after rejection, and agree.','Every filter was run on the deposited signals and after rejection, and all agree.')
for cl in ('fig3-sources-overlap-dmn',):
    O[cl]['deviations'].append('The regions are the AAL regions of the names the paper gives. "Superior frontal" is AAL\'s dorsolateral region (codes 2101 and 2102). Adding the orbital and medial superior frontal regions is shown as a variant and gives the same outcome.')
for cl in ('fig3-sources-overlap-dmn','fig3-majority-parietal'):
    O[cl]['deviations'].append('A reference the paper does not give was added, an IC picked at random in each participant (10,000 picks, five seeds). It does not enter the outcome.')
for cl in ('fig4b-onset-latency','fig4b-offset-decay','fig4b-p2p-faster'):
    O[cl]['deviations'].append('References the paper does not give were added, a bootstrap over participants and time courses rotated by a random amount (1,000 draws each, five seeds). They do not enter the outcome.')

# summary
c=cell('## Summary\n','markdown')
c.source=rp(c.source,'trials and the differences between groups depend on details the paper leaves open.','trials and the differences between groups depend on details the paper leaves open.\n\n**What the outcomes rest on.** Of the 20 phase locking claims, 8 have the same outcome under every filter\nwith and without the rejection of bad dipoles. The two that are not reproduced are failures under the\nassumed filter and signals, not plain failures. The P2P rise is significant under three of the five filters\non the deposited signals and under none after the rejection. The onset times are read from noisy curves.\nThe partial outcomes of the return after the stimulus and of the faster P2P sites are close to what their\nrules give by chance.')
c.source=rp(c.source,'does not prove, that the paper used it. It would make the P2P rise reproduced.','does not prove, that the paper used it. It would make the P2P rise, the 40 Hz peak of Figure 2c, the\n  faster P2P sites and the group order reproduced, and F2P highest throughout partial. The comparisons\n  between sets at rest point elsewhere: they are closer to the printed ones after the rejection (F2P\n  against P2P t = 8.23 to 8.60, printed 8.94) than on the deposited signals (6.24 to 6.56). No\n  combination matches everything.\n- Rejecting ICs lowers the rank of the signals to 4 to 17 and raises the PLV at rest (F2F from 0.292 to\n  0.428). Removing as many ICs at random raises it too (0.349 to 0.377), so part of the change is an effect\n  of rank.')
c.source=rp(c.source,'The ASR cutoff differs between participants (3 to 10), and all','The ASR cutoff differs between participants (3 to 10), though not detectably between groups or with\nthe main measures. The event clock is shown for 19 of the 33 recordings. The other 14 have a weak 40 Hz\nresponse (ER 1.17 against 4.79), which would explain it and does not prove their clock. All')
c.source=rp(c.source,'signals. The ASR','signals, in all 35 files. The ASR')
nbformat.validate(nb); nbformat.write(nb,R+'entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb')

# findings
F=rec['findings']
F[0]['statement']=rp(F[0]['statement'],'and summing all ICs gives back the signals.','and in every file summing all ICs gives back the signals, whose rank equals the number of ICs.')
F[1]['statement']+=' The cutoffs are spread unevenly over the groups, but not significantly so (p = 0.58), and none of the main measures goes with them.'
F[6]['statement']=rp(F[6]['statement'],'Was that the filter used','The comparisons between sets at rest are closer to the printed ones after dipole rejection (F2P against P2P t = 8.23 to 8.60 against 8.9443, and 6.24 to 6.56 on the deposited signals). Was that the filter used')
F[7]['statement']+=' The rejection lowers the rank of the signals to between 4 and 17 and raises the phase locking values, as removing ICs at random also does.'

# verification round 1
rows={}
for line in open(R+'transcripts/lahijanian-2024/verifier-1-report.md'):
    p=[x.strip() for x in line.strip().strip('|').split('|')]
    if len(p)==3 and p[0] in O: rows[p[0]]=(p[1].strip('*'),p[2])
import re
N='No change of outcome. '
resp={
'fig1a-psd-peak-40hz':'No change of outcome. dB rows are now counted apart from the readings, for every claim (B6).',
'fig1b-topography':'No change.',
'discussion-temporal-lower':'No change.',
'fig1c-es-fz-stimulus-vs-rest':N+'The notebook and the notes now say that O2 (b) compares unequal resolutions and so favours the stimulus (B8).',
'fig1c-es-variability':N+'The table now gives the largest possible ES beside twice the mean, and the conclusion says that the partial outcomes under O3 (b) are forced by it (B7).',
'fig2b-rest-f2p-highest':N+'A new table sets the statistics of every filter and cleaning beside the printed ones. For this claim those after dipole rejection are closer to the paper.',
'fig2b-f2p-increase':'No change.',
'fig2b-p2p-increase':'Kept as not reproduced, since the claims file makes w1 the main reading. The conclusion, the notes, the summary and the README now say that it is a failure under an assumed filter and not a plain failure (B1). A table of rest PLV against ICs kept, and the same analysis with as many ICs removed at random, show the effect of rank under the rejection (B2).',
'fig2b-f2f-no-increase':'No change.',
'fig2c-order-of-enhancement':'No change.',
'fig2c-only-40hz':N+'The spectrum was run for the four missing filters after dipole rejection (B5). None makes 40 Hz the largest P2P difference. The dependence on the filter and the cleaning is now stated in the conclusion (B1, B2).',
'fig2c-rest-f2p-all-bins':N+'The four missing readings were run (B5) and agree.',
'fig2c-theta-alpha-peaks':N+'The four missing readings were run (B5). All five filters give 4 of 6 peaks in band after rejection.',
'fig2d-er-f2p-correlation':N+'The conclusion now gives the split of the 40 readings, and the dB variants are counted apart as for every other claim (B6).',
'fig2d-er-p2p-correlation':N+'The conclusion now calls the match fragile and says under which readings it is lost. The dB variants are counted (B6).',
'fig2d-er-f2f-no-correlation':N+'dB rows are now counted apart (B6).',
'fig3-sources-overlap-dmn':N+'Added the densities of all ICs and of an IC picked at random in each participant (B10), and a variant with the orbital and medial superior frontal regions (B9). The choice of region is now stated as a deviation. The outcome is the same with the wider region. No file holds a placeholder dipole at the origin. All 60 pairs are mirror pairs.',
'fig3-majority-parietal':N+'Added the lobe shares of all ICs and the count expected from an IC picked at random in each participant (B10). Counts are now over 24 readings, of which 8 give not reproduced, with the dB variants apart (B6).',
'fig4a-stimulus-above-rest-each-trial':'No change.',
'fig4a-f2p-highest-throughout':N+'The conclusion now says that the narrower band is among the readings that give partial (B1).',
'fig4a-no-cumulative-effect':'No change.',
'fig4b-onset-latency':'Kept as not reproduced, by the rule of the claims file. Added a bootstrap over participants and a chance level (B4). The conclusion now gives them and says that the failure rests on assumptions and on times these data fix poorly (B1).',
'fig4b-offset-decay':'Kept as partially reproduced, as the criterion gives it. A chance level computed from the time courses themselves confirms the point (B3), with an undershoot in both sets in every draw, and the conclusion now says that this partial is what the criterion gives by chance. The rule is not a misreading of the paper, so no question was put to a reader.',
'fig4b-p2p-faster':N+'Added the bootstrap of both differences and the chance rate of each outcome (B4). The conclusion now says that the outcome says little.',
'fig4b-f2f-separates-ad':'No change.',
'fig4b-f2p-p2p-separate-mci':'No change.',
'fig4b-group-order':N+'The conclusion now gives the dependence on the filter and the cleaning (B1, B2). The ASR cutoffs were compared between groups and with the PLV (B11), and no relation was found.'}
assert set(resp)==set(O)==set(rows)
res=[]
for o in rec['outcomes']:
    v,reason=rows[o['claim']]; assert v==o['outcome'],(o['claim'],v)
    res.append({'claim':o['claim'],'agrees':True,'outcome':v,'reason':re.sub(r'^\[\d+\] ','',reason).replace('**',''),'response':resp[o['claim']]})
rec['verifications']=[{'date':'2026-12-30','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':'The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper\'s full text. The verifier tested the PLV, rank-sum and timing helpers on synthetic data and queried the archive\'s API for its file list. Its report is transcripts/lahijanian-2024/verifier-1-report.md. The B numbers are those of its list of problems.','results':res}]
# keep field order: verifications before findings
f=rec.pop('findings'); rec['findings']=f
class D(yaml.SafeDumper): pass
open(R+'attempts/lahijanian-2024-01.yaml','w').write(yaml.dump(rec,Dumper=D,sort_keys=False,allow_unicode=True,width=100))

p=R+'entries/lahijanian-2024/README.md'; t=open(p).read()
t=rp(t,'method. The rise among parietal sites depends on the passband and on whether bad dipoles are removed.','''method. The two claims not reproduced are failures under assumed settings, not plain failures. The rise
among parietal sites is significant under three of five filters on the deposited signals (p = 0.0017 with
the narrower passband, 0.057 with the one adopted) and under none after bad dipoles are removed. The onset
times come from noisy curves. The partial outcomes for the return after the stimulus and for the faster
parietal sites are close to what their criteria give by chance.''')
t=rp(t,'events against 40 Hz power (established for the group and for 19 of 35 recordings).','events against 40 Hz power (established for the group and for 19 of 35 recordings), the rank and ICA\nreconstruction of every recording, its dipole pairs, and whether the main measures go with the ASR cutoff.')
t=rp(t,'about six minutes','about nine minutes')
open(p,'w').write(t)
p=R+'entries/lahijanian-2024/entry.yaml'; t=open(p).read(); open(p,'w').write(rp(t,'runtime_minutes: 6','runtime_minutes: 9'))
E
cd  && python3 -c "
import yaml;t=open('attempts/lahijanian-2024-01.yaml').read();print('roundtrip',yaml.safe_dump(yaml.safe_load(t),sort_keys=False,allow_unicode=True,width=100)==t)"
cp attempts/lahijanian-2024-01.yaml $TMPDIR/w/rec0.yaml
(cd $TMPDIR/w && python3 text.py) && python tools/entry.py check entries/lahijanian-2024; git diff --stat; grep -n -i "\brather\b\|—" entries/lahijanian-2024/* attempts/lahijanian-2024-01.yaml | head
```

```
roundtrip True
Traceback (most recent call last):
  File "/tmp/claude-1001/w/text.py", line 117, in <module>
    v,reason=rows[o['claim']]; assert v==o['outcome'],(o['claim'],v)
                                      ^^^^^^^^^^^^^^^
AssertionError: ('fig2b-p2p-increase', 'not')
 entries/lahijanian-2024/gamma40.py                 |  81 +++-
 .../reproduce_lahijanian_2024.ipynb                | 430 +++++++++++++++++----
 2 files changed, 434 insertions(+), 77 deletions(-)
grep: entries/lahijanian-2024/__pycache__: Is a directory
```

**Agent**

The script hit the report's second table, which has the same column count. I'll keep each claim's first row and rerun.

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i "s/if len(p)==3 and p\[0\] in O: rows/if len(p)==3 and p[0] in O and p[0] not in rows: rows/" text.py && python3 text.py && cd  && python tools/entry.py check entries/lahijanian-2024; git diff --stat; grep -n -i "\brather\b\|—" entries/lahijanian-2024/*.* attempts/lahijanian-2024-01.yaml | head; git diff attempts | grep '^[-+]' | sed -n 1,60p; sed -n '/^verifications/,/^findings/p' attempts/lahijanian-2024-01.yaml | head -60
```

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/lahijanian-2024 2>&1 | tail -8; date -u
```

```
0 error(s)
 attempts/lahijanian-2024-01.yaml                   | 337 +++++++++++++---
 entries/lahijanian-2024/README.md                  |  11 +-
 entries/lahijanian-2024/entry.yaml                 |   2 +-
 entries/lahijanian-2024/gamma40.py                 |  81 +++-
 .../reproduce_lahijanian_2024.ipynb                | 430 +++++++++++++++++----
 5 files changed, 726 insertions(+), 135 deletions(-)
--- a/attempts/lahijanian-2024-01.yaml
+++ b/attempts/lahijanian-2024-01.yaml
-    not (39.45 Hz). All eight readings agree.
+    not (39.45 Hz). All four readings agree, and so do the four dB variants.
-    7.2e-08). It is higher in 29 of 33 participants, and every reading gives p < 0.05.
+    7.2e-08). It is higher in 29 of 33 participants, and every reading gives p < 0.05. The larger stimulus
+    ES under O2 (b), 4.52, comes with its finer stimulus spectrum. O2 (a) uses the same resolution in
+    both conditions.
-    over trials (O3 b), nobody exceeds twice the mean except under one dB variant, and the claim holds
-    only in part. ES per trial, the first reading, is adopted: the Methods say ES "was calculated for
-    each trial". Question for the authors. Was ES taken per trial and averaged, or from the averaged PSD,
-    and with which estimator?'
+    over trials (O3 b), the claim holds only in part in all four readings. That is forced, since twice
[... 108 more lines not kept]
```

```
Wed Dec 30 10:48:53 UTC 2026
Installed kernelspec registry-lahijanian-2024 in executed/lahijanian-2024/.venv/share/jupyter/kernels/registry-lahijanian-2024
0 error(s)
pass  reproduce_lahijanian_2024.ipynb  (517 s)

real	8m54.214s
user	24m42.114s
sys	0m31.597s
Wed Dec 30 10:57:48 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,re,yaml
nb=json.load(open('executed/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))
old=open('/tmp/claude-1001/nb.txt').read()
rec=yaml.safe_load(open('attempts/lahijanian-2024-01.yaml')); O={o['claim']:o for o in rec['outcomes']}
out=lambda c:''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
allout='\n'.join(out(c) for c in nb['cells'] if c['cell_type']=='code')
cs=nb['cells']
for i,c in enumerate(cs):
    t=(c['metadata'].get('tags') or [''])[0]
    if any(o['output_type']=='error' for o in c.get('outputs',[])): print('ERR',i)
    if t in('rank-and-plv','timing-references','irregularities'): print('##',t,'\n',out(c)[-1900:])
    if t.startswith('claim:'):
        lines=[l for l in out(c).splitlines() if l.startswith(' ') or l.startswith('dep') or l.startswith('rej')]
        res=''.join(cs[i+1]['source']); cl=t[6:]
        head=re.match(r'\*\*Result: (\w+(?: \w+)?)',res).group(1)
        m=re.search(r'main reading: (\w+)',out(c)).group(1)
        body=res.split('**',2)[2].strip().replace('\n',' '); n=' '.join(O[cl]['notes'].split('Question for')[0].split())
        print(cl,'|',head,'|',m,'|',O[cl]['outcome'],'| same text' if body==n else '| TEXT DIFFERS')
        # numbers in the conclusion not literally in this cell's or any output
        nums=set(re.findall(r'(?<![\w.])\d+\.\d+(?!\w)',res)); print('   not literal:',[x for x in nums if x not in allout])
E
git status --short | grep -v '^??'; git status --short entries attempts questions executed transcripts
```

```
fig1a-psd-peak-40hz | reproduced | reproduced | reproduced | same text
   not literal: []
fig1b-topography | reproduced | reproduced | reproduced | same text
   not literal: []
discussion-temporal-lower | reproduced | reproduced | reproduced | same text
   not literal: []
fig1c-es-fz-stimulus-vs-rest | reproduced | reproduced | reproduced | same text
   not literal: ['6.95']
fig1c-es-variability | reproduced | reproduced | reproduced | same text
   not literal: []
## rank-and-plv 
           0.802         0.807          0.490         0.462
  27   18    13          0.564         0.577          0.584         0.619          0.455         0.425
  32   18    13          0.193         0.454          0.432         0.573          0.303         0.319
  17   18    14          0.336         0.408          0.581         0.684          0.373         0.380
  12   17    14          0.373         0.373          0.652         0.652          0.307         0.311
  35   18    14          0.252         0.411          0.378         0.457          0.251         0.316
  16   18    15          0.256         0.273          0.484         0.488          0.501         0.501
  14   18    15          0.261         0.251          0.490         0.484          0.311         0.330
   8   18    17          0.340         0.342          0.299         0.301          0.310         0.307
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -c "8.23 to 8.60" text.py; sed -i 's/8\.23 to 8\.60/8.18 to 8.60/g; s/This is a failure under one assumed filter and not a plain failure of the claim\./This is a failure under the filter and signals assumed, not a plain failure of the claim./' text.py
R= cd $R; cp $TMPDIR/w/rec0.yaml attempts/lahijanian-2024-01.yaml; git show HEAD:entries/lahijanian-2024/README.md > entries/lahijanian-2024/README.md; git show HEAD:entries/lahijanian-2024/entry.yaml > entries/lahijanian-2024/entry.yaml
(cd $TMPDIR/w && python3 text.py) && rm -rf entries/lahijanian-2024/__pycache__ && grep -c "8.18 to 8.60" attempts/lahijanian-2024-01.yaml entries/lahijanian-2024/*.ipynb; time python tools/entry.py all entries/lahijanian-2024 2>&1 | tail -4; date -u
```

```
2
attempts/lahijanian-2024-01.yaml:1
entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb:1
Installed kernelspec registry-lahijanian-2024 in executed/lahijanian-2024/.venv/share/jupyter/kernels/registry-lahijanian-2024
0 error(s)
pass  reproduce_lahijanian_2024.ipynb  (516 s)

real	8m53.286s
user	24m35.725s
sys	0m30.290s
Wed Dec 30 11:07:08 UTC 2026
[This command modified 1 file you've previously read: attempts/lahijanian-2024-01.yaml. Call Read before editing.]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,yaml,subprocess
e=json.load(open('executed/lahijanian-2024/reproduce_lahijanian_2024.ipynb')); s=json.load(open('entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb'))
print('same sources',[''.join(c['source']) for c in e['cells']]==[''.join(c['source']) for c in s['cells']],'outputs in source',sum(bool(c.get('outputs')) for c in s['cells']))
new=yaml.safe_load(open('attempts/lahijanian-2024-01.yaml')); old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/lahijanian-2024-01.yaml']))
print('outcomes unchanged',[(o['claim'],o['outcome']) for o in new['outcomes']]==[(o['claim'],o['outcome']) for o in old['outcomes']],'| findings',len(old['findings']),len(new['findings']),'| verified',len(new['verifications'][0]['results']))
g=[(a,b) for a,b in zip(*[[l for c in n['cells'] for o in c.get('outputs',[]) for l in ''.join(o.get('text',[])).splitlines() if 'a stat' in l] for n in (e,e)])]
txt=''.join(''.join(o.get('text',[])) for c in e['cells'] for o in c.get('outputs',[]))
print('rejected F2P>P2P t 8.178 printed','8.178' in txt)
E
python tools/entry.py check entries/lahijanian-2024; git status --short entries attempts questions claims docs transcripts; ls entries/lahijanian-2024
```

```
same sources True outputs in source 0
outcomes unchanged True | findings 12 12 | verified 27
rejected F2P>P2P t 8.178 printed True
0 error(s)
 M attempts/lahijanian-2024-01.yaml
 M entries/lahijanian-2024/README.md
 M entries/lahijanian-2024/entry.yaml
 M entries/lahijanian-2024/gamma40.py
 M entries/lahijanian-2024/reproduce_lahijanian_2024.ipynb
README.md
__pycache__
entry.yaml
gamma40.py
reproduce_lahijanian_2024.ipynb
requirements.in
requirements.lock.txt
```

**Agent**

The round 1 revision of `lahijanian-2024-01` is done. The entry re-ran from a clean environment in 516 s and its checks pass with 0 errors. Nothing is committed.

## Outcomes
No outcome changed: 18 reproduced, 7 partially reproduced, 2 not reproduced, 0 blocked. The verifier gave the same outcome on all 27 claims, and the round is recorded under `verifications`.

## Added or corrected
- **Filter and cleaning (B1, B2):**
  - A new table gives each phase locking claim under all ten filter and cleaning combinations. 8 of the 20 claims keep the same outcome throughout.
  - The two "not reproduced" results are now described as failures under assumed settings, not plain failures.
  - The narrower band fits most of the paper's printed statistics best, but the comparisons between sets at rest fit better after dipole rejection. No combination matches everything.
  - Removing the same number of ICs at random also raises phase locking at rest, so part of the change after rejection comes from reduced rank.
- **Undershoot after the stimulus (B3):** time courses not tied to the stimulus "undershoot" in all 5,000 draws. The conclusion now says this "partial" is what the criterion gives by chance.
- **Latencies (B4):** I added a bootstrap and chance levels. The rise times are poorly fixed, and the data do not settle which set returns faster.
- **Missing spectra (B5):** the four missing filters were run after rejection. The three adopted outcomes stand.
- **Reading counts and score limits (B6–B8):** dB variants are now counted apart for every claim. The notebook also states the forced "partial" readings and the unequal spectral resolution.
- **Sources (B9, B10):**
  - An IC picked at random in each participant matches the named-region excess in about 2% of picks, and the parietal count in about 2.6%.
  - The low density in the default network is not clearly below chance.
  - A wider superior frontal region gives the same outcome.
- **Dataset checks (B11 and section C):**
  - All 35 files hold every IC, and none has a placeholder dipole at the origin.
  - The artifact-cleaning (ASR) cutoff shows no detectable link to diagnostic group or the main measures.

## Not done
- **Undershoot rule:** I put no question to a reader, because the verifier found no misreading of the paper. The weakness is in the criterion itself.
- **Order of decisions:** the notebook cannot prove when the main reading was chosen. It now says the claims file names those readings.
- **Event clock:** it is still not shown for 14 of the 33 recordings. Their weak 40 Hz response would explain that but does not prove the clock.
- **One-minute rest before the task:** it is not deposited, so it could not be followed up.

## End of run

33 turns, 39 minutes, $3.65 at API prices, result: success.
