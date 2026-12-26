# miltiadous-2021 · claims-check · run 51931963063

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/miltiadous-2021.yaml "$f"; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/miltiadous-2021.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Miltiadous et al. (2021), "Alzheimer's Disease and Frontotemporal Dementia: A Robust
2	# Classification Method of EEG Signals and a Comparison of Validation Methods", Diagnostics 11(8),
3	# 1437, doi:10.3390/diagnostics11081437, on OpenNeuro ds004504.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access full text served by Europe PMC (PMC8391578, JATS flattened to text):
8	# main text, Methods, Tables 1 to 5 and legends. The paper names no supplement. The flattened text
9	# drops Equations 1 to 4 and the two figures, so these were read from the same article's XML at
10	# Europe PMC and its images at PubMed Central. Equation 1 is accuracy = (TP + TN) / all, Equation 2
11	# sensitivity = TP / (TP + FN), Equation 3 specificity = TN / (TN + FP), and Equation 4 the standard
12	# deviation (SD) with divisor N, not N - 1. Figure 1 is the OpenViBE processing diagram, Figure 2
13	# the TP, TN, FP, FN table.
14	# Code: none linked. The Data Availability Statement says "Not applicable". Neither the OpenViBE
15	# scenario, the Python scripts nor the Weka files are public according to the paper.
16	#
17	# Data the paper used (Section 2.1, Table 1; values in brackets are SD).
18	# - 28 participants from the 2nd Department of Neurology, AHEPA General University Hospital of
19	#   Thessaloniki, one resting-state EEG each, seated, relaxed, eyes closed.
20	#     AD   10 (6 male, 4 female), age 70.5 (7.1), MMSE 19.7 (2.76), CDR 1 (0.54), 24 (9.88) months
[... 406 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-diagnostics11081437.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -3; grep -h -A25 "^checks:" $(grep -l "^checks:" claims/*.yaml | head -2); grep -n "checks" tools/claims_check.py | head
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and p
[... 25 more lines not kept]
```

**Agent**

Table arithmetic and paragraph pointers look checkable from the text. The equations and Figure 1 aren't in it, so I'll look at the source the header cites.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p src && cd src
curl -sSL -m 60 -o a.xml https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8391578/fullTextXML; ls -l; 
python3 -I - "$PWD/a.xml" <<'E'
import re,sys
t=open(sys.argv[1],errors='replace').read()
for m in re.findall(r'<disp-formula.*?</disp-formula>',t,re.S): print(re.sub(r'\s+',' ',m)[:1500],'\n')
for m in re.findall(r'<fig .*?</fig>',t,re.S): print(m[:800])
E
python3 - <<'E'
T={'acc':[[96,99.1,95,96.2,80,96],[94.2,98,98,97,77,97],[93.8,97.7,90,91,69,95]],'sens':[[96.6,98.6,96,98,94,96],[94.1,98,98.5,97,98,98],[95.6,97.8,91,96,80,96]],'spec':[[95,99,94,94.4,58,96],[94.4,98,95,97,62,99],[91.3,97.5,89.1,86,54,94]]}
print({k:sum(x>90 for r in v for x in r) for k,v in T.items()})
L=[[78.5,77.07,73,68,63,60],[79.6,86.3,69.2,75,73.8,67.3],[73,64,61,68,52,51]]
print([sum(r)/6 for r in L]); d=[a-b for r,s in zip(T['acc'],L) for a,b in zip(r,s)]; print(min(d),max(d),sum(d)/18)
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat $TMPDIR/src/a.xml; curl -sS -m 40 -o /dev/null -w "%{http_code}\n" https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/
```

Result: the fetched text is not kept.

**Agent**

Europe PMC returned a server error, so I'll retry it and also use the PMC page.

**Agent calls Bash**

```bash
cd $TMPDIR/src
for i in 1 2 3; do curl -sSL -m 60 -o a.xml https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8391578/fullTextXML; [ $(stat -c%s a.xml) -gt 5000 ] && break; sleep 5; done
curl -sSL -m 60 -o p.html https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/; ls -l
grep -oE 'https://cdn[^" ]+\.(jpg|png|gif)' p.html | sort -u
python3 -I - "$PWD/a.xml" "$PWD/p.html" <<'E'
import re,sys
for p in sys.argv[1:]:
    t=open(p,errors='replace').read()
    for m in re.findall(r'<disp-formula.*?</disp-formula>|<table class="disp-formula.*?</table>',t,re.S): print(p[-6:],re.sub(r'\s+',' ',m)[:1200],'\n')
E
```

Result: the fetched text is not kept.

**Agent**

Equations 1 to 4 match the header. Next is Figure 1.

**Agent calls Bash**

```bash
cd $TMPDIR/src
grep -oE 'xlink:href="[^"]+\.(jpg|tif|png)"|<graphic[^>]+>' a.xml | sort -u
head -c 600 p.html; echo; grep -oiE '<title>[^<]*' p.html
curl -sSL -m 30 -o f1.jpg -w "%{http_code} %{content_type} %{size_download}\n" https://europepmc.org/articles/PMC8391578/bin/diagnostics-11-01437-g001.jpg &
curl -sSL -m 30 -o f2.jpg -w "%{http_code} %{content_type} %{size_download}\n" https://www.ebi.ac.uk/europepmc/articles/PMC8391578/bin/diagnostics-11-01437-g001.jpg &
wait; file f1.jpg f2.jpg
```

Result: the fetched text is not kept.

**Agent**

PMC serves a CAPTCHA and the other hosts refuse the image, so Figure 1 stays unchecked. I'll check the Weka options M6 cites, then edit.

**Agent calls Bash**

```bash
cd $TMPDIR/src
for c in trees/RandomForest trees/J48 lazy/IBk functions/SMO; do curl -sSL -m 30 -o $(basename $c).html https://weka.sourceforge.io/doc.stable-3-8/weka/classifiers/$c.html & done; wait
for c in RandomForest J48 IBk SMO; do echo "== $c"; sed 's/<[^>]*>//g' $c.html | grep -iE -A2 'maxFolds|^ *-(N|depth|R|K|C) |backfitting|number of folds|default' | head -50; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/miltiadous-2021.yaml'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#    eight on the right, Fz-Cz and Cz-Pz). Readings: (m1) the 16 lateral derivations and Fz-Cz; (m2)
#    the 16 lateral derivations and Cz-Pz; (m3) all 18.
""","""#    eight on the right, Fz-Cz and Cz-Pz). Readings: (m1) the 16 lateral derivations and Fz-Cz; (m2)
#    the 16 lateral derivations and Cz-Pz. All 18 is a variant only, not a reading, since the paper
#    counts 17 channels and 137 headers; it is shown and does not decide an outcome.
""")
r("""# Tolerances: for LOPO accuracies, the paper's own SD over iterations; otherwise 10% of the value, or 0
# for counts.""","""# Tolerances: for LOPO accuracies, the paper's own SD over iterations; for the ages and MMSE scores of
# Table 1, the SD given there; otherwise 10% of the value, or 0 for counts.""")
r("""(iii) every AD/FTD SD is at least 9.9 (the
    lowest in Table 3, less 10%).""","""(iii) every AD/FTD SD is at least 9.9 (the
    lowest AD/FTD SD in Table 3, 11, less 10%).""")
r("""    classified as AD; (c) a tendency only, the share of FTD epochs classified as AD exceeds the share of
    AD epochs classified as FTD. Reproduced when, under one reading, it holds for all six classifiers;
    partially reproduced when the best reading holds for three to five; not reproduced otherwise. The
    10-fold""","""    classified as AD. A weaker measure, (c), is a tendency without "most", the share of FTD epochs
    classified as AD exceeding the share of AD epochs classified as FTD. Reproduced when (a) or (b) holds
    for all six classifiers; partially reproduced when (a) or (b) holds for three to five, or (c) holds
    for all six; not reproduced otherwise. The 10-fold""")
r("""    10-fold results are shown""","""    10-fold results are shown""") if False else None
r("""where Table 2 has a lower specificity than sensitivity for all
    six classifiers (by only 0.3 points for random forests).""","""where Table 2 has a lower specificity than sensitivity for all
    six classifiers (by only 0.3 points for random forests), which means more FTD called AD than the
    reverse only if AD is the positive class (c1 of M7).""")
open(p,'w',encoding='utf-8').write(s)
E
git diff --stat; grep -n "m3\|first$" claims/miltiadous-2021.yaml
```

```
claims/miltiadous-2021.yaml | 20 +++++++++++---------
 1 file changed, 11 insertions(+), 9 deletions(-)
58:#    (sum of squares) of the epoch after a band-pass filter for the band. Figure 1 uses the first
89:# Readings are combined as follows, so that the runs stay few: the main analysis uses the first
```

**Agent**

Weka's options match M6. Now I'll add the check entry and re-run the checker.

**Agent calls Bash**

```bash
cat >> claims/miltiadous-2021.yaml <<'E'
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header M1. Reading (m3), all 18 derivations, is now a variant that does not decide an outcome. Section 2.2 paragraph 3 fixes 17 montaged channels and 137 headers, so 18 is not a reading the paper allows.
  - Header, tolerances. The rule left out the Table 1 means, whose tolerance is the SD in Table 1; added, to match table1-cohort.
  - lopo-adftd-low-accuracy. The bound of 9.9 was said to come from the lowest SD in Table 3. That is 5.8 (decision trees, AD/CN); 9.9 comes from the lowest AD/FTD SD, 11. Wording corrected, bound unchanged.
  - lopo-adftd-ftd-called-ad. Reading (c), a tendency without "most", could give reproduced on its own, but Section 4 paragraph 6 says "most FTD cases". It now gives at most partially reproduced. Also added that the Table 2 comparison supports the claim only if AD is the positive class (c1), which the paper does not say.
  - Open. Figure 1 could not be opened in this check (PubMed Central asked for a CAPTCHA and the other addresses tried refused the image). What M3 and M5 say of it (filter before resampling, FFT, Spectrum Average) is unchecked. Equations 1 to 4 were checked in the Europe PMC XML and the Weka options and defaults of M6 in Weka's stable 3.8 class pages; both agree with the header.
  - Open. M5 puts (e1), read from Figure 1, first, while the text of Section 2.2 paragraph 2 (filters for the five bands, then energy) is closest to (e3). The order was kept because the figure could not be seen. If the readings give different outcomes, the author has to weigh this.
  - Open. The 17 channels, the maxFolds setting, the classifier settings, the pairing of held-out participants and the positive class for AD/FTD are not fixed by the paper. The header names readings or a stated assumption for each.
  - Open. The paper gives no participant identifiers, so its 28 participants may not be identifiable in a larger collection.
  - Open. The bounds for "almost all", "far above", "low" and "high" in the criteria, and the rules for partially reproduced, are this file's choices, not the paper's.
E
python tools/claims_check.py claims/miltiadous-2021.yaml paper/10.3390-diagnostics11081437.txt
grep -nP '—|–|\brather\b' claims/miltiadous-2021.yaml; git status --short; git diff | head -80
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/miltiadous-2021.yaml: 15 claims, 13 quotes, 0 statistical values, 0 problems` (same result before and after my edits).

**Ready:** yes, `ready: true`. The statements, quotes, sources and expected values match the paper, and each main finding has a claim. I recomputed the figures derived from Tables 2 and 3, and they hold. No claim id, statement or expected value changed.

**Changes**
- **Header M1 (channels):** using all 18 derivations is now a variant that cannot decide an outcome. The paper fixes 17 channels and 137 headers.
- **Header, tolerances:** the rule now says that the Table 1 means use the SDs given in Table 1.
- **`lopo-adftd-low-accuracy`:** the 9.9 bound comes from the lowest AD/FTD SD (11), not the lowest in Table 3 (5.8). I corrected the wording and left the bound as it was.
- **`lopo-adftd-ftd-called-ad`:**
  - The weak reading, a tendency without "most", now gives at most partially reproduced, because the paper says "most FTD cases".
  - The Table 2 comparison is now marked as supporting the claim only if AD is the positive class.

**Open**
- **Figure 1 is unchecked:** PubMed Central asked for a CAPTCHA and two other addresses refused the image. What the file says about filter order, FFT and "Spectrum Average" rests on the first reader. I did confirm Equations 1 to 4 in the Europe PMC XML, and the Weka options in Weka's documentation.
- **Band energy:** the file puts the reading from Figure 1 (FFT amplitude) first, but the text is closer to band-pass filtering and then energy. I kept the order; the author must weigh this if the readings give different outcomes.
- **Not fixed by the paper:** these are named in the file with readings or stated assumptions:
  - which 17 channels were used
  - the "maxFolds" setting and the other classifier settings
  - how held-out participants are paired
  - the positive class for AD/FTD
- **Participants:** the paper gives no identifiers, so its 28 participants may not be identifiable in a larger dataset.
- **Judging bounds:** the bounds for "almost all", "far above", "low" and "high", and the rules for partial reproduction, are the file's choices, not the paper's.

Nothing was committed or pushed.

## End of run

13 turns, 2 minutes, $0.94 at API prices, result: success.
