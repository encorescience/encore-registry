# tso-2018 · claims-check · run 52837450376

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools; wc paper/*.txt claims/tso-2018.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/tso-2018.yaml $f; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/tso-2018.yaml"
}
```

```
1	# Claims for Tso, Rutherford, Fang, Angstadt & Taylor (2018), PLOS ONE 13(5), e0196503, "The 'social
2	# brain' is highly sensitive to the mere presence of social information: An automated meta-analysis
3	# and an independent study", doi:10.1371/journal.pone.0196503, tested on OPENNEURO:ds001339.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read: the version of record as served by PubMed Central (PMC5933734), full text including the
8	# Methods, both tables and all legends, in paper/10.1371-journal.pone.0196503.txt, and the only
9	# supplement, S1 Table (the IAPS image numbers per condition). There is no PDF under paper/ and the
10	# text garbles Table 2 and leaves out the figures and the data availability statement, so these were
11	# read from the publisher's copy of the same article (journals.plos.org, article XML and the images of
12	# Figures 1 to 3). Bayes factors in Figure 3 are printed numbers in that image.
13	#
14	# Code. The paper links no analysis code. It names SPM8, SPM12, FSL (mcflirt) and the anovaBF command
15	# of the R package BayesFactor. Every method below is from the text, a legend or a table, or is named
16	# as open. The data availability statement gives the dataset (openneuro ds001339 version 00001,
17	# doi:10.5281/zenodo.1210217) and the NeuroSynth page of the term "social".
18	#
19	# Data the paper used, as it reports them (Materials and methods). Fifteen healthy participants, one
20	# lost to archival errors, so 14 (4 female), 23 to 50 years (mean 38.6, SD 10.1). Appraisal task with
[... 351 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0196503.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import zipfile,re
x=zipfile.ZipFile('paper/10.1371-journal.pone.0196503.supp-pone.0196503.s001.docx').read('word/document.xml').decode()
print(re.sub('<[^>]+>',' ',x.replace('</w:tr>','\n'))[:4000])
E
grep -l "^checks" claims/*.yaml | head -3; grep -h -A12 "^checks" $(grep -l "^checks" claims/*.yaml | head -2); cat papers/datasets/tso-2018.yaml
mkdir -p $TMPDIR/p; cd $TMPDIR/p; B=https://journals.plos.org/plosone/article
curl -sL -o a.xml "$B/file?id=10.1371/journal.pone.0196503&type=manuscript"; for i in 1 2 3; do curl -sL -o g$i.png "$B/figure/image?size=large&id=10.1371/journal.pone.0196503.g00$i"; done; file *; echo $PWD
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g1.png"
}
```

Result: no output.

## Prompt

[Image: original 1622x2352, displayed at 1379x2000. Multiply coordinates by 1.18 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g3.png"
}
```

Result: no output.

Result: no output.

**Message**

[Image: original 2220x1611, displayed at 2000x1451. Multiply coordinates by 1.11 to map to original image.]

**Agent calls Bash**

```bash
cd /tmp/claude-1001/p; python - <<'E'
import re
x=open('a.xml').read()
i=x.find('<table-wrap id="pone.0196503.t002"'); t=x[i:x.find('</table-wrap>',i)]
for r in re.findall('<tr.*?</tr>',t,re.S): print(re.findall(r'<td[^>]*>.*?</td>|<th[^>]*>.*?</th>',r,re.S))
for k in ['Data Availability','data-availability','BayesFactor','ref id="pone.0196503.ref030"','ref id="pone.0196503.ref026"']:
  for m in re.finditer(k,x): print(k,'::',re.sub('<[^>]+>',' ',x[m.start():m.start()+700])[:450])
E
```

```
['<th align="center">Area</th>', '<th align="center">Cluster (voxels)</th>', '<th align="center">Peak Z</th>', '<th align="center">x, y, z</th>']
['<td align="left" rowspan="3">Medial prefrontal cortex (mPFC) extending across ventral and dorsal regions</td>', '<td align="center">210</td>', '<td align="center">4.01</td>', '<td align="center">-6, 56, -14</td>']
['<td align="center">a</td>', '<td align="center">3.61</td>', '<td align="center">-6, 56, 16</td>']
['<td align="center">a</td>', '<td align="center">3.24</td>', '<td align="center">0, 53, -8</td>']
['<td align="left"/>\n<td align="center">a</td>', '<td align="center">4.64</td>', '<td align="center">-36, -7, -20</td>']
['<td align="left" rowspan="3">R occipito-temporal junction (OTJ)</td>', '<td align="center">695</td>', '<td align="center">5.14</td>', '<td align="center">48, -73, 4</td>']
['<td align="center">a</td>', '<td align="center">4.65</td>', '<td align="center">54, -40, 16</td>']
['<td align="center">a</td>', '<td align="center">4.45</td>', '<td align="center">51, -79, -5</td>']
['<td align="left" rowspan="3">L occipito-temporal junction (OTJ) / fusiform gyrus</td>', '<td align="center">1006</td>', '<td align="center">5.06</td>', '<td align="center">-54, -73, 7</td>']
['<td align="center">a</td>', '<td align="center">4.65</td>', '<td align="center">-36, -58, -17</td>']
['<td align="center">a</td>', '<td align="center">4.47</td>', '<td align="center">-45, -82, -2</td>']
['<td align="left" rowspan="3">Precuneus / posterior cingulate cortex (PCC)</td>', '<td align="center">704</td>', '<td align="center">4.67</td>', '<td align="center">-3, -46, 22</td>']
['<td align="center">a</td>', '<td align="center">4.64</td>', '<td align="center">3, -61, 25</td>']
['<td align="center">a</td>', '<td align="center">4.62</td>', '<td align="center">-3, -58, 49</td>']
['<td align="left" rowspan="3">R amygdala / hippocampus / temporal pole</td>', '<td align="center">144</td>', '<td align="center">3.85</td>', '<td align="cen
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import zipfile,re
x=zipfile.ZipFile('paper/10.1371-journal.pone.0196503.supp-pone.0196503.s001.docx').read('word/document.xml').decode()
rows=[re.findall(r'\b\d{4}\b',re.sub('<[^>]+>',' ',r)) for r in x.split('</w:tr>')]
rows=[r for r in rows if r]; f=[i for r in rows for i in r]; print('S1',len(rows),{len(r) for r in rows},len(f),len(set(f)))
p='claims/tso-2018.yaml'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R('''# M1. Preprocessing (fMRI acquisition and processing, paragraph 2). SPM8 and FSL; slice timing by sinc
#   interpolation; realignment''','''# M0. Open details and grades. Where a criterion names several readings of a method the paper leaves
#   open (normalization in M1, interpolation in M4, eigenvector in M5, the map in fig2-map-overlap),
#   every combination is run and shown. The outcome is the one they all give. When they differ, the
#   author adopts the reading the paper best supports, says why, and marks the outcome as resting on an
#   assumption (docs/protocol.md, Reader, step 3). The grades "partially reproduced" in all criteria,
#   and the distances used to match regions, are this file's rules, stated before any analysis; the
#   paper gives none.
# M1. Preprocessing (fMRI acquisition and processing, paragraph 2; the 3 mm voxel size is in paragraph
#   1). SPM8 and FSL; slice timing by sinc interpolation with a Hanning kernel; realignment''')
R('''#   subject, as reported, is the paper's.
''','''#   subject, as reported, is the paper's. "1 voxel" is open too, 3 mm (slice thickness and normalized
#   voxel) or 3.125 mm (in plane, 20 cm over 64); the same rule settles it.
''')
R('''#   baseline. The regressors are the 20 s blocks of the design (Appraisal task, paragraph 1). Serial
#   correlations''','''#   baseline. The regressors are read as the 20 s blocks of the design (Appraisal task, paragraph 1).
#   The paper does not say outright that the 4 images of a block are of one condition; "2 regressors"
#   and the counts (60 images per condition, 15 blocks of 4) fit that. If the presentation order shows
#   mixed blocks, each image is modelled for its 5 s under its own condition. Serial correlations''')
R('''(reference
#   31 gives version 0.9.12-2), a model with Socialness as fixed factor against a null model, with subject as a random factor in both. The
#   prior scales''','''(reference
#   31 gives version 0.9.12-2), a model with Socialness as fixed factor against a null model, with
#   subject as a random factor in both. The prior scales''')
R('''    Reproduced when, under one interpolation, all peaks, sizes and centres are within tolerance.
    Partially reproduced when that holds for at least 6 of the 11 clusters.''','''    Reproduced when all peaks, sizes and centres are within tolerance. Partially reproduced when that
    holds for at least 6 of the 11 clusters. The two interpolations are combined as M0 says.''')
R('''    when a significant cluster contains the first peak of its row in Table 2 or a voxel within 6 mm of
    it. The paper gives no matching rule; 6 mm is its smoothing kernel. The nine peaks are mPFC''','''    when a significant cluster contains the peak given here from Table 2 or a voxel within 6 mm of it.
    The paper gives no matching rule; 6 mm is its smoothing kernel. The nine regions and their peaks
    are mPFC''')
R('''    are a majority rule stated here before the analysis. Significant clusters outside these regions
    are listed.''','''    are a majority rule stated here before the analysis. The two normalizations are combined as M0
    says. Significant clusters outside these regions are listed. The extension of the left cluster to
    the fusiform gyrus (peak -36, -58, -17 in Table 2) and of the amygdala clusters to hippocampus and
    temporal pole is reported and not judged.''')
R('''    amygdala bilaterally, and the higher Z than the first mPFC peak also suggests; (b) it is a peak of
    the mPFC cluster, as printed. Only its Z is tested under either. Reproduced when all 17 values
    are within tolerance under one normalization; partially reproduced when at least 9 are. The
    further''','''    amygdala bilaterally, and which also fits that its Z is higher than the first mPFC peak and that
    every other cluster lists at most three peaks, in falling order of Z; (b) it is a peak of the mPFC
    cluster, as printed, with the table's note a, "Peak voxel part of a single super-cluster". Only
    its Z is tested under either. Reproduced when all 17 values are within tolerance; partially
    reproduced when at least 9 are. The two normalizations are combined as M0 says. The further''')
R('''    significant at FDR-corrected p < .05, or (b) all voxels at uncorrected p < .005. Reproduced when,
    under one reading, each''','''    significant at FDR-corrected p < .05, or (b) all voxels at uncorrected p < .005. The legend speaks
    of "regions significant in both", which favours (a). The readings are combined as M0 says.
    Reproduced when each''')
R('''    Reproduced when all 11 do, partially reproduced when 6 to 10 do. The sizes''','''    Reproduced when all 11 do, partially reproduced when 6 to 10 do, not reproduced otherwise. The
    readings are combined as M0 says. The sizes''')
R('''    of the nine. Not reproduced otherwise. The other two''','''    of the nine. Not reproduced otherwise. The readings are combined as M0 says. The other two''')
R('''  criterion: A claim of absence, judged on the paper's test, the Bayes factor of M6 on the ROI values of
    M5, at the paper's threshold of 1.''','''  criterion: A claim of absence, judged on the paper's test, the Bayes factor of M6 on the ROI values of
    M5 (from M1, M2 and M4, readings combined as M0 says), at the paper's threshold of 1.''')
R('''    Reproduced when all 11 values are within tolerance under one combination of readings. Partially
    reproduced''','''    Reproduced when all 11 values are within tolerance. The readings are combined as M0 says. Partially
    reproduced''')
R('''  statement: The temporo-parietal junction, often implicated in theory of mind, did not show up in the
    NeuroSynth''','''  statement: The temporo-parietal junction, a region often implicated in social cognitive processes such
    as theory of mind, did not show up in the NeuroSynth''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-30
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, S1 Table, and the publisher's article XML (Table 2, data availability) and images of Figures 1 to 3. All quotes, p-values, Table 1 and Table 2 values and the 11 Bayes factors agree with them.
  - Opening comment, M0 added. Several criteria passed a claim when it held under any one reading of an open method, or did not say how readings combine. The protocol asks for the outcome all readings give, or the best supported one as an assumption. M0 also says that the partial grades and matching distances are not the paper's.
  - table1-neurosynth-values, table2-social-regions, table2-cluster-values, fig2-map-overlap, fig3-social-higher-all-rois, fig3-bf-nine-of-eleven, fig3-no-credible-effect-ifg-ltp and fig3-bayes-factor-values, criterion. Now refer to M0 for combining readings, for the reason above.
  - Opening comment, M1. The Hanning kernel was missing, the 3 mm voxel size is in paragraph 1 and not 2, and the size of "1 voxel" in the movement limit was not named as open.
  - Opening comment, M2. The paper does not say outright that each block holds one condition. This is now named as a reading, with what to do if blocks are mixed.
  - table2-social-regions, criterion. It spoke of nine peaks, each the first of its row, but lists ten peaks for nine regions, and two (dorsal mPFC and left amygdala) are not first in a printed cluster. Reworded; the peaks are unchanged. Parts of the statement it does not judge (left fusiform, hippocampus, temporal pole) are now named.
  - table2-cluster-values, criterion. Added the table's note a, which supports reading (b), and the order and number of peaks per cluster, which support reading (a).
  - fig2-map-overlap, criterion. Added that the legend's wording favours reading (a).
  - fig3-social-higher-all-rois, criterion. The case of fewer than 6 ROIs was not graded; added.
  - discussion-tpj-absent, statement. The paper says the TPJ is often implicated in social cognitive processes, with theory of mind as its example. Reworded to that.
  - Not settled, fig1a-ratings-matched and fig1b-appraisal-time. The paper names no test. The paired test over participants is inferred from the bars and error bars of Figure 1 and stays an assumption.
  - Not settled, table2-cluster-values. Whether the peak at -36, -7, -20 is a cluster of its own cannot be decided from the paper; only its Z is tested.
  - Not settled, the NeuroSynth claims and all that use the map. The paper gives no database version, only the count of 1,000 studies.
  - Not settled, normalization algorithm (M1) and the images over which the eigenvector is taken (M5). The paper is silent, and both can change values.
  - Not settled, discussion-tpj-absent. The paper gives no definition of the TPJ, so the claim has no test the data can decide.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/tso-2018.yaml paper/10.1371-journal.pone.0196503.txt; python -c "
import yaml;c=yaml.safe_load(open('claims/tso-2018.yaml'))['checks'];print(all(isinstance(x,str) for x in c[0]['changes']),repr(c[0]['date']))"; grep -nP "\x{2014}|\brather\b" claims/tso-2018.yaml; git status --short; git diff | grep '^[-+]' | head -120
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/tso-2018.yaml: 12 claims, 9 quotes, 4 statistical values, 0 problems`, before and after my edits.

I also checked the file against S1 Table and, on the publisher's site, the article XML (Table 2, data availability) and the images of Figures 1 to 3. The recorded p-values, the Table 1 and 2 values and the 11 Bayes factors all match. Every main finding has a claim, and no claim comes from another source.

**Changes**
- **Opening comment:**
  - **M0 (new):** says how to combine readings of a method the paper leaves open, following the protocol. The outcome is the one all readings give; otherwise it is the best supported one, marked as an assumption. It also says the partial grades and matching distances are the registry's, not the paper's.
  - **M1:** added the Hanning kernel, corrected the source of the 3 mm voxel size, and named the size of "1 voxel" as open.
  - **M2:** now says that one condition per block is a reading, and what to do if blocks are mixed.
- **The Table 1, Table 2, Figure 2 and Figure 3 claims (8 in all):** criteria now refer to M0. Four had passed a claim if any single reading matched.
- **`table2-social-regions`:** the criterion called ten peaks "nine" and wrongly said each was the first of its row. I reworded it, left the peaks unchanged, and named the parts of the statement it does not judge.
- **`table2-cluster-values`:** added evidence for both readings of the left amygdala row, including the table's note a.
- **`fig2-map-overlap`:** noted that the legend favours cluster-significant voxels.
- **`fig3-social-higher-all-rois`:** added the missing "not reproduced" grade.
- **`discussion-tpj-absent`:** reworded the statement to match the paper: "often implicated in social cognitive processes", with theory of mind as the example.

**Still open**
- **Figure 1:** the paper names no test. The paired test is inferred from the error bars.
- **Table 2:** the paper does not settle whether the peak at -36, -7, -20 is its own cluster.
- **NeuroSynth:** no database version is given, only the count of 1,000 studies.
- **Methods:** the normalization algorithm and the images used for the eigenvector are not stated.
- **TPJ:** the paper does not define it, so that claim cannot be decided from the data.

**Ready:** yes (`ready: true`). The open points are named in the file. Nothing was committed or pushed.

## End of run

13 turns, 2 minutes, $0.95 at API prices, result: success.
