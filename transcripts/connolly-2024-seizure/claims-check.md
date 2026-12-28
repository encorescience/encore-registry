# connolly-2024-seizure · claims-check · run 52257678319

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; for f in paper/*.txt; do wc "$f"; python tools/claims_check.py claims/connolly-2024-seizure.yaml "$f"; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/connolly-2024-seizure.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Claims for Connolly et al. (2024), PLOS ONE, doi:10.1371/journal.pone.0307906.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the version of record (PubMed Central PMC11356443, JATS XML flattened), full text with
6	# Methods, and the whole supplement (S1 File and S1 to S6 Tables, DOCX). Figures 1 to 6 were read as
7	# images from the PLOS ONE site, because the stored text has none and S6 Table prints no
8	# significance marks. The peer review published with the paper was also read; it adds no method.
9	# The paper links no analysis code, so no code was read. The dataset's title and description on
10	# the archive were read; its files and data were not.
11	#
12	# Data the paper used, as it reports them:
13	# - Two rhesus macaques, one male and one female, NHP 1 and NHP 2. Focal temporal lobe seizures were
14	#   induced by penicillin injected in the right hippocampus (HPC), 6,000 to 10,000 I.U. per session,
15	#   giving multiple seizures over 4 to 6 hours. Injections were at least 2 weeks apart. The number of
16	#   sessions is not given.
17	# - 73 seizures, 14 in NHP 1 and 59 in NHP 2, marked by hand in Spike 2.
18	# - Local field potential (LFP) from the HPC and the substantia nigra (SN) at the same time, each with
19	#   a 12-contact electrode (4 rings of 3 segments), sampled at 2 kHz with a Blackrock Cerebus. NHP 2
20	#   also had a chronic HPC lead (DIXI D08-15AM) and 2 ECoG electrodes over the ipsilateral
[... 792 more lines not kept]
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
ls -laR paper | head -40; cut -c1-6000 paper/10.1371-journal.pone.0307906.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/10.1371-journal.pone.0307906.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f; cat papers/datasets/connolly-2024-seizure.yaml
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
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import sys,zipfile,re
import xml.etree.ElementTree as ET
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
for f in sys.argv[1:]:
    print('=====',f[-9:])
    b=ET.fromstring(zipfile.ZipFile(f).read('word/document.xml'))[0]
    t=lambda e:''.join(x.text or '' for x in e.iter(W+'t'))
    for e in b:
        if e.tag==W+'tbl':
            for r in e.iter(W+'tr'): print(' | '.join(t(c).strip() for c in r.iter(W+'tc')))
        else:
            if t(e): print(t(e))
E
python -I $TMPDIR/d.py paper/*.docx
mkdir -p $TMPDIR/figs; for i in 1 2 3 4 5 6; do curl -sL -m 60 -o $TMPDIR/figs/g$i.png -w "%{http_code} %{size_download}\n" "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0307906.g00$i"; done; file $TMPDIR/figs/*
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g1.png"
}
```

Result: no output.

## Prompt

[Image: original 2250x582, displayed at 2000x517. Multiply coordinates by 1.13 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g3.png"
}
```

Result: no output.

**Message**

[Image: original 2100x1568, displayed at 2000x1493. Multiply coordinates by 1.05 to map to original image.]

Result: no output.

**Message**

[Image: original 2198x1732, displayed at 2000x1576. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g5.png"
}
```

Result: no output.

**Message**

[Image: original 2242x1176, displayed at 2000x1049. Multiply coordinates by 1.12 to map to original image.]

Result: no output.

**Message**

[Image: original 2248x1931, displayed at 2000x1718. Multiply coordinates by 1.12 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g6.png"
}
```

Result: no output.

**Message**

[Image: original 2155x1677, displayed at 2000x1556. Multiply coordinates by 1.08 to map to original image.]

**Agent calls Bash**

```bash
python -c "import PIL,scipy;print(PIL.__version__,scipy.__version__)"; python - <<'E'
try:
    from scipy.stats import chi2_contingency as c
    print(c([[8,3,3],[36,15,8]])[:2],c([[8,3],[36,15]],correction=False)[:2],c([[8,3],[36,15]])[:2])
    print(c([[2,12,0,1],[34,9,12,3]])[:2])
except Exception as e: print(e)
E
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL,scipy;print(PIL.__version__,scipy.__version__)
    ^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
No module named 'scipy'
```

**Agent calls Bash**

```bash
for u in jsiegle/chronux/master/chronux/spectral_analysis/helper/getparams.m jsiegle/chronux/master/spectral_analysis/helper/getparams.m jsiegle/chronux/master/chronux_2_11/spectral_analysis/helper/getparams.m; do curl -s -m 30 https://raw.githubusercontent.com/$u | grep -n -i "tapers\|pad=" ; done
cat > $TMPDIR/e.py <<'E'
p='claims/connolly-2024-seizure.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""# - SN power on the axes of Figure 4D is ten times higher than in S3 Table.
""","""# - SN power on the axes of Figure 4D is ten times higher than in S3 Table.
# - HPC power at 13-25 Hz in NHP 2 after the seizure is 0.028 in S1 Table and about 0.003 in Figure 2E.
# - Results 3.2 limits the rise of HPC/SN coherence to the onset, but S2 Table and Figure 3B also mark
#   NHP 1 as higher than pre-ictal at 13-25 Hz in the offset and post-ictal periods (p < 0.05).
""")
r("""    Figure 1A). How contacts were normalized is open;""","""    Figure 1A). Methods 2.5.1 normalizes each electrode contact before the subtraction, while Methods
    2.4 says the ECoG was recorded in a bipolar montage, so for SI the order is open; the two contacts
    are normalized and then subtracted where they are stored apart, and the stored bipolar trace is
    normalized where only that exists. How contacts were normalized is open;""")
r("""    pre-ictal value, both inside the tolerances.
""","""    pre-ictal value, both inside the tolerances. The claim is judged on the onset period. The
    offset and post-ictal periods at 13-25 Hz are reported, because S2 Table and Figure 3B mark both
    as higher than pre-ictal in NHP 1 (p < 0.05), which the words "limited to" leave out, and as
    different from pre-ictal in NHP 2 (p < 0.01), lower in Figure 3B.
""")
r("""    S3 Table means are shown and are not decisive (arbitrary units).
- id: fig4e-coh""","""    S3 Table means are shown and are not decisive (arbitrary units). Figure 4D and S3 Table also mark
    onset power at 13-25 Hz as higher for HAS than for LAF (Mann-Whitney, p < 0.05), which the text
    does not state; it is reported and does not count.
- id: fig4e-coh""")
r("""    heads RHY with n=44, taken as a misprint for the 21 of the Results.
""","""    heads RHY with n=44, taken as a misprint for the 21 of the Results. Figure 5E also marks two
    differences between patterns at 1-7 Hz that the text does not state, ARR against RHY at offset
    (p < 0.05) and ARR against BS post-ictally (p < 0.01); they are reported and do not count.
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-28
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added two places where the paper disagrees with itself, HPC power at 13-25 Hz after the seizure in NHP 2 (S1 Table 0.028, Figure 2E about 0.003) and the NHP 1 coherence rises at offset and post-ictal that Results 3.2 leaves out (S2 Table, Figure 3B).
  - fig2e-hpc-power-onset, M1. Said how the SI pair is normalized, which was left unsaid. Methods 2.5.1 normalizes each contact before subtraction and Methods 2.4 records the ECoG in a bipolar montage, so the order is named as open.
  - fig3b-hpc-sn-coherence-onset. Said that the claim is judged on the onset, and that the offset and post-ictal marks at 13-25 Hz are reported, because in NHP 1 they are increases that the sentence "limited to" does not mention.
  - fig4d-sn-power-laf-has. Added the HAS against LAF mark at 13-25 Hz onset (Figure 4D, S3 Table) as reported only, since no sentence of the paper states it.
  - fig5e-sn-power-postictal. Added the two marks between patterns at 1-7 Hz (Figure 5E) as reported only, since no sentence of the paper states them.
  - Open. The normalization, the tapers and the Bonferroni family (M1, M3, M7) are not given anywhere in the paper or its supplement. The second taper reading (time-bandwidth 2, 3 tapers) is this file's choice and has no source in the paper; the level of coherence depends on the number of tapers, so the expected coherence means do too.
  - Open. "Chi-square 0.22" for the onset patterns may be a p-value or a statistic. The counts of Figure 4C give neither (p 0.75, statistic 0.57 with all three categories), so it is recorded as a p-value and is not a target.
  - Open. The marks in Figures 6D and 6E have no brackets, so the pattern each is compared with is a reading.
  - Open. The NHP 2 pie of Figure 5D (about half ARR) does not match the 35 ARR of 59 in Results 3.5.
  - Open. The cuts for a partial outcome (such as four of six pairs) are this file's and not the paper's; the criteria say so for most of them.
  - Not checked. The header's statement that the published peer review adds no method; the review is not under paper/.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/connolly-2024-seizure.yaml paper/10.1371-journal.pone.0307906.txt; grep -nP "—|\brather\b" claims/connolly-2024-seizure.yaml; git status --short; git diff --stat
```

Result: the fetched text is not kept.

**Agent**

The claims file for `connolly-2024-seizure` is ready for an attempt (`ready: true`). I found no wrong quote, statistic or expected value, so the changes below only add detail.

**Checker, after my edits:** `claims/connolly-2024-seizure.yaml: 22 claims, 22 quotes, 41 statistical values, 0 problems`

I checked every claim against the full text, the DOCX supplement tables and Figures 1 to 6, which I viewed on the PLOS site. Each main finding in the Results has a claim, and every claim comes from this paper.

**Changes, by claim**
- **Header:** I added two places where the paper disagrees with itself.
  - NHP 2 post-ictal hippocampal power at 13-25 Hz is 0.028 in S1 Table but about 0.003 in Figure 2E.
  - Results 3.2 limits the HPC/SN coherence rise to seizure onset, but S2 Table and Figure 3B also mark rises at offset and post-ictally in NHP 1.
- **`fig2e-hpc-power-onset` (M1):** the file did not say how the cortical (SI) pair is normalized. The order of normalizing and subtracting is now named as open.
- **`fig3b-hpc-sn-coherence-onset`:** the claim is judged on the onset only. The 13-25 Hz marks at offset and post-ictally are reported.
- **`fig4d-sn-power-laf-has` and `fig5e-sn-power-postictal`:** differences between patterns that are marked in the figures but not stated in the text are now reported, and do not count.
- **`checks`:** I added the entry dated 2026-12-28.

**What remains open** (recorded under `checks`)
- **Unstated methods:** the paper does not give the normalization, the tapers or the Bonferroni family. The second taper reading is the file's own choice, and the expected coherence means depend on the tapers.
- **"Chi-square 0.22":** this could be a p-value or a statistic, and the Figure 4C counts give neither. It is recorded as a p-value and is not a target.
- **Figures 6D and 6E:** the marks between patterns have no brackets, so what each is compared with is a reading.
- **Figure 5D:** the NHP 2 pie shows about half ARR, against 35 of 59 in the Results.
- **Partial-outcome cut-offs:** these are the file's, not the paper's.
- **Not checked:** the header says the published peer review adds no method. That review is not under `paper/`.

Nothing was committed or pushed.

## End of run

22 turns, 2 minutes, $1.09 at API prices, result: success.
