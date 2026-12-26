# peterson-2020 · claims-check · run 51924961397

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; for t in paper/*.txt; do python tools/claims_check.py claims/peterson-2020.yaml "$t"; done; grep -n "Reader" -A60 docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/peterson-2020.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Peterson, Galván, Hernández & Spies (2020), Heliyon 6(3):e03425, "A feasibility
2	# study of a complete low-cost consumer-grade brain-computer interface system", on
3	# OpenNeuro ds003810.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC7056654), in
8	# paper/10.1016-j.heliyon.2020.e03425.txt: abstract, all sections, figure legends (Figures 1 to
9	# 11). The paper has no tables and states that no additional information is available, so there
10	# is no supplement. No PDF was supplied, so the figures could not be read. Values shown only in
11	# figures (per-subject accuracies in Figure 9, maps in Figure 10, KVIQ-10 scores, R and p in
12	# Figure 11) are not known here.
13	#
14	# Code read.
15	# C1 github.com/vpeterson/MI-OpenBCI, commit 57b4c04fd9f3d02bac85380cd86ddbad74973000, the
16	#    repository the paper links. Read: Matlab files (EEG and EMG processing), OpenViBE scenario
17	#    and Lua stimulator, README and general information notes. It also holds raw EEG and EMG
18	#    recordings, which were not opened. It has no code for CSP, PFBCSP, PTFBCSP, the
19	#    cross-validation, the maps or the KVIQ correlation.
20	# C2 The RCSP toolbox of F. Lotte (GPL version, files dated 2010-10-28), which the paper names
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 103,330p docs/protocol.md; ls paper; grep -ln "^checks" claims/*.yaml | head -3; f=$(grep -l "^checks" claims/*.yaml | head -1); grep -n "^checks" -A25 $f
```

```
better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
   - Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/c && cd $TMPDIR/c && curl -sSL -m 60 https://api.github.com/repos/vpeterson/MI-OpenBCI/git/trees/57b4c04fd9f3d02bac85380cd86ddbad74973000?recursive=1 | grep '"path"' | head -120; python3 -c "
from math import comb
for n in(150,160):
  c=0
  for k in range(n+1):
    c+=comb(n,k)/2**n
    if c>=.95: print(n,k,100*k/n,c);break"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 8,75p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 76,150p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/c && B=57b4c04fd9f3d02bac85380cd86ddbad74973000; curl -sSL -m 60 "https://api.github.com/repos/vpeterson/MI-OpenBCI/git/trees/$B?recursive=1" -o t.json; python3 - <<'E'
import json
for t in json.load(open('t.json'))['tree']:
    if not any(x in t['path'] for x in('RAW','_FILT_')): print(t['path'],t.get('size'))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/c && B=https://raw.githubusercontent.com/vpeterson/MI-OpenBCI/57b4c04fd9f3d02bac85380cd86ddbad74973000; for f in README.md "EEG data/EEG general info" "EEG data/Raw data/Format info" "EMG Data/EMG general info" "Matlab files/EEG processing/ExtractTrialsMI.m" "Matlab files/EEG processing/GenerateData.m" "Matlab files/EMG processing/"{DetectEMGActivation,EMGdetect,EnvelopeEMG,ExtractRestEMG,ExtractTrialsEMG,filterRawEMG}.m "OpenViBe Scenarios/motor-imagery-bci-graz-stimulator.lua"; do echo "=== $f"; curl -sSL -m 60 "$B/${f// /%20}"; done
curl -sSL -m 60 "$B/OpenViBe%20Scenarios/mi-1-acquisition.xml" | grep -n -i -A60 "temporal filter" | grep -iE "name>|value>" | head -40
```

**Agent calls Bash**

```bash
sed -n 150,194p paper/*.txt | cut -c1-4000
```

```
=== README.md
# MI-OpenBCI
You will find here the raw EEG and EMG data acquired by using the OpenBCI kit, as well as the  OpenViBE scenarios and the Matlab Codes used for the protocol display and post-processing, respectively.

# Database
The clean database, ready to use for further decoding algorithms can be found [here](https://github.com/ProMABLab/Database-MIOpenBCI).

# Paper Citation
If you use the dataset or any function provided here, please cite the following work:

@article{peterson2020feasibility,
  title={A feasibility study of a complete low-cost consumer-grade brain-computer interface system},
  author={Peterson, Victoria and Galv{\'a}n, Catalina and Hern{\'a}ndez, Hugo and Spies, Ruben},
  journal={Heliyon},
  volume={6},
  number={3},
  pages={e03425},
  year={2020},
  publisher={Elsevier}
}
[... 572 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/c; curl -sSL -m 60 "https://api.github.com/repos/vpeterson/gsda/git/trees/ff7c693298c6fa6d40e13fe126e57e0cf6924fc9?recursive=1" | grep '"path"'; for f in Example_sda_gsda.m gslda.m BestBeta.m; do echo "== $f"; curl -sSL -m 60 https://raw.githubusercontent.com/vpeterson/gsda/ff7c693298c6fa6d40e13fe126e57e0cf6924fc9/$f | head -150; done; curl -sSL -m 60 https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/master/README.md | head -80; curl -sSL -m 60 https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/main/README.md | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/c; G=https://raw.githubusercontent.com/vpeterson/gsda/ff7c693298c6fa6d40e13fe126e57e0cf6924fc9; for f in kld.m spasm/normalize.m BasicLDA.m; do echo "== $f"; curl -sSL -m 60 $G/$f; done; grep -n "RCSP\|rcsp\|Lotte" $OLDPWD/paper/*.txt | cut -c1-300; for u in https://sites.google.com/site/fabienlotte/research/code-and-softwares https://sites.google.com/site/fabienlotte/code-and-softwares; do curl -sL -m 60 "$u" | grep -oiE 'https?://[^"&<> ]*(rcsp|drive\.google|\.zip)[^"&<> ]*' | sort -u | head; done
```

**Agent calls Bash**

```bash
grep -n "checks" tools/claims_check.py | head; grep -rn "checks" tools/*.json schemas/ 2>/dev/null | head; git status --short | head
```

Result: the fetched text is not kept.

```
5:Validates the file against schemas/claims.schema.json, checks every quote word for word
schemas/paper-match.schema.json:27:          "by": {"type": "string", "description": "checks, agent, or the name of the person who set the verdict."},
schemas/paper-match.schema.json:43:          "checks": {
schemas/claims.schema.json:209:    "checks": {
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
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/r && cd $TMPDIR/r; i=0; for id in 0B93wwoGtlGkmYWJjODktVFNfUFU 0B93wwoGtlGkmazNiaE9hanlRQk0 0B93wwoGtlGkmdHItVHNQeVdQVDQ 0B93wwoGtlGkmemZ0QmxDVnJzSHM; do curl -sL -m 120 --max-filesize 30000000 "https://drive.google.com/uc?export=download&id=$id" -o $id.bin; file $id.bin; unzip -l $id.bin 2>/dev/null | grep -iE "learnCSP|extractCSP|LDA_Train|evaluateRCSP"; done
for z in *.bin; do for f in learnCSP.m extractCSPFeatures.m LDA_Train.m evaluateRCSPAlgo.m; do unzip -p $z "*/$f" 2>/dev/null | grep -vE '^\s*%' ; done; done | head -230
grep -n -A30 '"checks"' $OLDPWD/schemas/claims.schema.json
```

Result: the fetched text is not kept.

**Agent**

The RCSP download needs an interactive Google Drive page, so I'll record that part as not rechecked. Applying the corrections now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/peterson-2020.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""# the subject excluded for EMG activity, and S01 and S11 as dismissed for acquisition problems.
""","""# the subject excluded for EMG activity, and S01 and S11 as dismissed for acquisition problems.
# The two accounts differ. The paper counts 12 subjects and loses two (one for EMG activity, one
# for EMG data lost to a bad wire), while C1 has 13 identifiers and loses three. Both keep 10.
""") if "# the subject excluded for EMG activity" in s else r("""#    the subject excluded for EMG activity, and S01 and S11 as dismissed for acquisition problems.
""","")
r("""# M7 Validation. 10 x 10-fold cross-validation per subject. Every step of the algorithm that
#    learns from data (CSP filters, scaling, GSDA, classifier) is fit on the training folds. A
#    subject's accuracy is the mean over the 10 x 10 folds, and the average is the mean over the
#    10 subjects (MI detection performance, paragraph 5; Figure 9 legend).
""","""# M7 Validation. 10 x 10-fold cross-validation per subject. A subject's accuracy is the mean over
#    the 10 x 10 folds, and the average is the mean over the 10 subjects (MI detection
#    performance, paragraph 5; Figure 9 legend). Every step that learns from data (CSP filters,
#    scaling, GSDA, classifier) is fit on the training folds. The paper does not say this; it is
#    the usual meaning of cross-validation, and C3's example does so for scaling, GSDA and LDA.
""")
r("""#    Readings, both from C3, with features standardised on the training folds, anisotropy
#    matrices built from the symmetric Kullback-Leibler divergence of each feature between
#    classes (100 bins) as in Example_sda_gsda.m, and an LDA on the projection: (a) the example's
""","""#    Readings, both from C3, with each feature centred and scaled to unit Euclidean length over
#    the training trials (spasm/normalize.m, the scaling gslda.m assumes; the l1 bound depends on
#    it) and test trials scaled by the same means and lengths (the example divides them by the
#    square root of the length, which does not match its training scaling), anisotropy
#    matrices D1 and D2 built from the symmetric Kullback-Leibler divergence of each feature
#    between classes (100 bins) as in Example_sda_gsda.m, and an LDA on the projection
#    (BasicLDA.m, pooled covariance, priors from the class counts): (a) the example's
""")
r("""    windows are active (C1 requires more than 50 of 100, a variant). How the two muscles combine
    is open. Readings are (a) either channel contaminated, (b) both channels, (c) each channel
    counted alone. Reproduced when,""","""    windows are active (C1 requires more than 50 of 100, a variant). The rest segment is cut from
    the filtered RUN0 signal before its envelope is computed (C1, ExtractRestEMG.m and
    DetectEMGActivation.m). The paper does not say how the two muscles combine. Readings, both
    computed in C1 (DetectEMGActivation.m), are (a) a trial is contaminated when either channel
    is, and (b) each channel is counted alone. Reproduced when,""")
r("""    Reproduced when, under one reading, this holds in the channel average of every run. The
""","""    Both readings and the rule over runs are this file's choice, and the outcome rests on them.
    Reproduced when, under one reading, this holds in the channel average of every run. The
""")
r("""median over channels is a run's value. Reproduced when,""","""median over channels is a run's value. The readings, the median and the count of subjects are
    this file's choice, and the outcome rests on them. Reproduced when,""")
r("""    reproduced when any has p < 0.05. R and p are reported either way. The""","""    reproduced when any has p < 0.05. The accuracies are those of the reading of O1 to O6 adopted
    for the accuracy claims; R and p under the other readings are reported as variants. R and p
    are reported either way. The""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, data. Added that the paper and C1 count subjects differently (12 with two lost, against 13 identifiers with three lost), since the text gave both without saying they disagree. Both keep 10.
  - Header M7. Fitting every learning step on the training folds was cited to the paper, which says only 10 x 10-fold cross-validation. It is now named as the usual meaning of the term, with C3's example as support.
  - Header O5. Features were said to be standardised. C3 (spasm/normalize.m, called by Example_sda_gsda.m) centres them and scales them to unit Euclidean length, and the l1 bound of reading (a) depends on that scale. Corrected, with the example's mismatched test scaling and the priors of its LDA (BasicLDA.m) named.
  - emg-one-subject-excluded. Removed the reading "both channels", which neither the paper nor C1 supports. DetectEMGActivation.m computes the either-channel count and the count of each channel, now readings (a) and (b). Added that C1 cuts the rest segment before computing its envelope, which affects the threshold.
  - fig7-filter-removes-50hz and fig7-50hz-noise-2-to-4-times. The measures and the rules over runs, channels and subjects are not in the paper; the criteria now say they are this file's choice and that the outcome rests on them.
  - fig11-kviq-no-correlation. The criterion did not say which accuracies enter the correlation when readings of O1 to O6 differ. It now uses the reading adopted for the accuracy claims, because absence is judged on one test.
  - Open. The RCSP toolbox (C2) could not be downloaded in this check, so what M4 and O2 to O4 say of its files was not checked again. C1 and C3 were read at the commits given and agree with the file as corrected.
  - Open. Reference [26] was not available, so the GSDA settings behind the PFBCSP and PTFBCSP accuracies (O5) are readings from C3, not the paper's stated method.
  - Open. No PDF was supplied, so the per-subject accuracies (Figure 9), the maps (Figure 10) and R and p (Figure 11) could not be compared with the claims.
  - Open. Discussion, paragraph 5 also reports that EEG and EMG could not be acquired simultaneously on one computer. No claim was added, as it is a practical limitation with no measure and the recordings cannot test it.
"""
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/peterson-2020.yaml paper/*.txt; git diff claims | head -150; grep -nP "—|\brather\b" claims/peterson-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/  - Open. Reference \[26\] was not available, so/  - Open. The file says reference [26] could not be read, and this check did not try again, so/; s/C1 and C3 were read at the commits given and agree with the file as corrected\./The C1 and C3 code files the claims cite were read at the commits given and agree with the file as corrected./' claims/peterson-2020.yaml
python tools/claims_check.py claims/peterson-2020.yaml paper/*.txt; tail -5 claims/peterson-2020.yaml | cut -c1-250; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file for `peterson-2020` is ready for an attempt (`ready: true`).** I corrected it and added the `checks` entry. Nothing is committed.

**Checker:** `claims/peterson-2020.yaml: 16 claims, 16 quotes, 0 statistical values, 0 problems`

No statement, quote, source, expected value or tolerance needed changing. I recomputed the accuracy thresholds: 85/150 is 56.67% (printed as 56.66%) and 90/160 is 56.25%. I also read the linked code at the commits the file gives.

**Changes**
- **Header, subjects:** the paper counts 12 subjects and loses two, while the repository has 13 identifiers and loses three. Both keep 10. The file now says the accounts differ.
- **Header M7 (cross-validation):** fitting every learning step on the training folds was credited to the paper, which does not say it. It is now named as the usual meaning of cross-validation.
- **Header O5 (GSDA settings):** features were said to be standardised. The code scales them to unit length, and one reading's penalty bound depends on that scale. This is the correction most likely to affect results.
- **`emg-one-subject-excluded`:** I removed the "both channels" reading, which neither the paper nor the code supports. I also added how the code computes the rest envelope.
- **`fig7-filter-removes-50hz` and `fig7-50hz-noise-2-to-4-times`:** the criteria now say that their measures and decision rules are this file's choice.
- **`fig11-kviq-no-correlation`:** the criterion now says which accuracies enter the correlation when the readings differ.

**Still open**
- **CSP toolbox (RCSP):** I could not download it, so what M4 and O2 to O4 say about its files was not rechecked.
- **Reference [26]:** the file says it could not be read, and I did not try again. The GSDA settings behind the PFBCSP and PTFBCSP accuracies are therefore readings from the first author's other code, not the paper's stated method.
- **Figures 9 to 11:** no PDF was supplied, so per-subject accuracies, maps, and R and p values could not be compared.
- **Simultaneous EEG and EMG:** the paper also reports that both could not be acquired at once. I added no claim, because it is a practical limitation with no measure.

## End of run

17 turns, 2 minutes, $1.03 at API prices, result: success.
