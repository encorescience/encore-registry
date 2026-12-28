# frassineti-2024 · claims · run 52150991475

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper; wc paper/*.txt; ls claims | head -30; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00367.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; pdfinfo paper/*.pdf; pdftotext -layout paper/*.pdf - | head -400; ls papers/datasets | grep -i frass; cat papers/datasets/frassineti-2024.yaml; grep -ril siena --include=*.yaml . | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The main text, Methods and supplement are all here. Next I'll read the supplement and the linked code.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00367.supp-netn-8-2-541-s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone https://github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indices r 2>&1; cd r && git log --format='%H %ad %s' | head; ls -la; cat *.m README* | head -700
```

**Agent calls Bash**

```bash
cat papers/match/physionet-siena-scalp-eeg.yaml; python3 -c "import fitz" ; python3 -c "import pypdf"; ls docs
```

```
Cloning into 'r'...
fatal: could not read Username for 'https://github.com': No such device or address
/bin/bash: line 1: cd: r: No such file or directory
total 8
drwxr-xr-x 2 runner runner 4096 Dec 27 18:36 .
drwx------ 7 runner runner 4096 Dec 27 18:36 ..
cat: '*.m': No such file or directory
cat: 'README*': No such file or directory
Shell cwd was reset to
```

```
# Whether each paper PhysioNet:siena-scalp-eeg names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: physionet
  id: siena-scalp-eeg
date: '2026-12-27'
papers:
- doi: 10.1162/netn_a_00367
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The paper re-analyses this dataset. It names the Siena Scalp EEG Database as its data, and its 14 subjects, 47 seizures, 128 hours and 512 Hz sampling match the archive's description.
  evidence:
  - source: Methods, Siena Scalp EEG Database
    quote: In this study, the publicly available Siena Scalp EEG Database
[... 29 more lines not kept]
```

**Agent**

GitHub asks for a login when a repository doesn't exist or is private. I'll check whether it was moved.

**Agent calls Bash**

```bash
curl -sI https://github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indices | head -5; curl -s https://api.github.com/users/CatramboneVincenzo/repos | head -60; curl -s "https://api.github.com/search/repositories?q=Brain-Heart-Interaction-Indices" | grep -E 'full_name|"fork"|pushed|total|message'; curl -s "https://api.github.com/search/repositories?q=brain+heart+interplay" | grep -E 'full_name|"description"|total'
```

**Agent calls Bash**

```bash
curl -s "https://archive.org/wayback/available?url=github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indices"; echo; curl -s "https://web.archive.org/cdx/search/cdx?url=github.com/CatramboneVincenzo/*&output=txt&limit=50"; echo; curl -s "https://archive.softwareheritage.org/api/1/origin/https://github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indices/visit/latest/"
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

The linked URL is dead. The same author has a repository named `...-Indexes` that describes itself as this model, so I'll read that.

**Agent calls Bash**

```bash
cd $TMPDIR/code && git clone -q https://github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indexes r 2>&1; cd r && git log --format='%H %ad %s' | head; ls -la; wc *; cat README*; cat *.m
```

```
99069a563e20136ca6294d423b1350265121a506 Wed May 21 13:22:27 2025 +0200 Delete BHImodel.m
faac8489047b6cf71751f40a11a77a25cef52e50 Wed May 21 13:22:08 2025 +0200 Update BHImodel.m
ac26dec65a5b7dafe96427a85ff8288e3a89f3aa Wed May 21 13:19:19 2025 +0200 Update README.md
40af5b701321a2645b8c622e5e7005312ae0b140 Wed May 21 13:16:47 2025 +0200 Add files via upload
e58e8205d51b43ef1243985a73bc913c8c724cdd Wed May 21 13:14:43 2025 +0200 Update README.md
f538e7a7fdfc3b25d0ea568a9ca06807eabb0244 Tue Sep 10 16:57:08 2019 +0200 Update README.md
41317e508f895a68e6e235d0aef6b7d9aebdd3ba Tue Sep 10 16:55:01 2019 +0200 Update README.md
5338da106205f115571b01f5d0845fe5cfd8ff39 Tue Sep 10 16:42:23 2019 +0200 Add files via upload
145d29c4328309f1af5c7b628f1ff7c9264e3f2d Tue Sep 10 16:42:01 2019 +0200 Delete BHImodel.m
9b719c834442d05d75219bb31a1b94098be0dbf2 Tue Sep 10 16:06:43 2019 +0200 Update README.md
total 68
drwxr-xr-x 3 runner runner  4096 Dec 27 18:36 .
drwxr-xr-x 3 runner runner  4096 Dec 27 18:36 ..
drwxr-xr-x 7 runner runner  4096 Dec 27 18:36 .git
-rw-r--r-- 1 runner runner  2265 Dec 27 18:36 BHI_InsideModel.m
-rw-r--r-- 1 runner runner  7391 Dec 27 18:36 BHImodel_wT.m
-rw-r--r-- 1 runner runner 35149 Dec 27 18:36 LICENSE
-rw-r--r-- 1 runner runner  3701 Dec 27 18:36 README.md
-rw-r--r-- 1 runner runner  3608 Dec 27 18:36 SDGM_LFHF.m
   57   229  2265 BHI_InsideModel.m
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r && git log --stat --format='%h %ad %s' | cat; git show 5338da1:BHImodel.m | sed -n '55,220p'
mkdir -p $TMPDIR/fig && cd $TMPDIR/fig
curl -sL -m 60 -o oa.xml "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC11168720"; head -c 800 oa.xml; echo
curl -sL -m 100 -o epmc.zip -w '%{http_code} %{size_download}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11168720/supplementaryFiles?includeInlineImage=true"; file epmc.zip
curl -sL -m 60 -A 'Mozilla/5.0' "https://pmc.ncbi.nlm.nih.gov/articles/PMC11168720/" -o p.html; grep -oE 'https://cdn[^" ]+\.(jpg|png)' p.html | sort -u | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig && mkdir -p z && cd z && unzip -oq ../epmc.zip; ls -la; pwd
```

```
total 1892
drwxr-xr-x 2 runner runner    4096 Dec 27 18:37 .
drwxr-xr-x 3 runner runner    4096 Dec 27 18:37 ..
-rw-r--r-- 1 runner runner   14611 Dec 27 18:37 netn-8-2-541-g001.gif
-rw-r--r-- 1 runner runner  157749 Dec 27 18:37 netn-8-2-541-g001.jpg
-rw-r--r-- 1 runner runner   12401 Dec 27 18:37 netn-8-2-541-g002.gif
-rw-r--r-- 1 runner runner  118635 Dec 27 18:37 netn-8-2-541-g002.jpg
-rw-r--r-- 1 runner runner   16097 Dec 27 18:37 netn-8-2-541-g003.gif
-rw-r--r-- 1 runner runner  135288 Dec 27 18:37 netn-8-2-541-g003.jpg
-rw-r--r-- 1 runner runner 1461115 Dec 27 18:37 netn-8-2-541-s001.pdf
/tmp/claude-1001/fig/z
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z/netn-8-2-541-g001.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z/netn-8-2-541-g002.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z/netn-8-2-541-g003.jpg"
}
```

Result: no output.

**Agent**

Now a closer look at Figure 1, for the panels where a claim depends on which channels are significant.

**Agent calls Bash**

```bash
cd $TMPDIR/fig && python3 -I -c "
from PIL import Image
im=Image.open('z/netn-8-2-541-g001.jpg').convert('RGB');print(im.size)
im.crop((130,135,700,550)).resize((1995,1452),3).save('a.png')" || which convert magick ffmpeg; sed -n 215,230p ~/work/encore-registry/encore-registry/docs/protocol.md; grep -n -i 'partially' ~/work/encore-registry/encore-registry/docs/protocol.md | head
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
### 1. Establish what can be tested

Do this before any analysis.

1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
   deposited more than once (identical traces, frame counts or annotations),
   report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
   unless an earlier one matches the claims file's description better. Say
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'EOF'
import textwrap
W=dict(test="Wilcoxon signed-rank test", corr="spatial cluster permutation correction, cluster size 2")
def stat(p=0.01, rel="<", n="38 seizure events from 13 subjects", about=None):
    s="  statistics:\n"
    lead="  - "
    if about: s+=f"  - about: {about}\n"; lead="    "
    s+=f"{lead}test: {W['test']}\n    p: {p}\n    p_relation: \"{rel}\"\n    corrected: {W['corr']}\n    n: {n}\n"
    return s
out=[]
def claim(id, statement, source, criterion, quote=None, inferred=None, stats=""):
    def f(k,v):
        assert ": " not in v and " #" not in v, (id,k)
        assert "\u2014" not in v
        return textwrap.fill(f"{k}: {' '.join(v.split())}",96,initial_indent="  ",subsequent_indent="    ",break_long_words=False,break_on_hyphens=False)+"\n"
    s=f"- id: {id}\n"+f("statement",statement)+f("source",source)
    if quote: s+=f("quote",quote)
    if inferred: s+=f("inferred",inferred)
    s+=stats+f("criterion",criterion)
    out.append(s)

HEAD='''# Claims for Frassineti, Catrambone, Lanata & Valenza (2024), Network Neuroscience 8(2), 541-557,
# on PhysioNet siena-scalp-eeg.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at.
#
# Text read: the version of record as served by PubMed Central (PMC11168720, JATS flattened), main
# text and Methods, and the supplement PDF (netn-8-2-541-s001, Figures S1 to S4). The main PDF was
# not supplied; the images of Figures 1 to 3 were read from the Europe PMC package of the article.
#
# Data the paper used: the Siena Scalp EEG Database, 14 subjects (9 male, 5 female, 20 to 71 years),
# simultaneous EEG and ECG at 512 Hz, 128 hours in all, 47 seizures labelled by clinicians with
# onset and offset; focal left temporal (9 subjects), focal right temporal (4) and focal to
# bilateral tonic-clonic (1). 29 EEG channels: Fp1, F3, C3, P3, O1, F7, T3, T5, Fc1, Fc5, Cp1, Cp5,
# F9, Fz, Cz, Pz, Fp2, F4, C4, P4, O2, F8, T4, T6, Fc2, Fc6, Cp2, Cp6, F10. Subject PN10 lacks Fc1,
# Fc5, Cp1, Cp5, F9, Fc2, Fc6, Cp2, Cp6 and F10 (19 channels used). PN12 was excluded for too little
# preictal and postictal data, leaving 38 seizures from 13 subjects. The paper does not list them.
#
# Code: the paper links github.com/CatramboneVincenzo/Brain-Heart-Interaction-Indices, which returned
# 404 on 2026-12-27. The same author's Brain-Heart-Interaction-Indexes describes itself as the 2019
# model the paper cites, and was read in its place, at two commits.
#   f538e7a (2019-09-10), the last before the paper: BHImodel.m, the model alone. It takes EEG and
#   HRV power series as inputs and does not compute them.
#   99069a5 (2025-05-21), after the paper: SDGM_LFHF.m (computes the power series), BHImodel_wT.m
#   and BHI_InsideModel.m, with different scaling and constants from 2019.
# It holds the model only: none of the paper's preprocessing, statistics or figure code.
#
# The method shared by all claims ("the standard test", and its open details and readings) is
# written out once, in the criterion of fig1-htb-lf-widespread. BtH is brain-to-heart, HtB is
# heart-to-brain. "Pair" means one of the 16 combinations of direction, EEG band and HRV band.
schema_version: 2
paper: doi:10.1162/netn_a_00367
claims:
'''
STD="Judged on the standard test (criterion of fig1-htb-lf-widespread) under each of its readings. "

claim("fig1-htb-lf-widespread",
"Heart-to-brain interplay from HRV low-frequency (LF) power to the EEG delta, theta and alpha bands is higher before seizures than after them, over most EEG channels.",
"Results, paragraph 3 (HtB interplay); Figure 1, third row",
"""THE STANDARD TEST, used by the other claims. Fixed by the Methods.
Windows are the 10 min before the labelled clinical onset and the 10 min after the labelled clinical offset (Signal Preprocessing).
EEG is band-pass FIR filtered at 1 to 32 Hz. R peaks come from the ECG, with Kubios 2.2 medium artifact correction and visual inspection; RR intervals are interpolated with the cubic method at 4 Hz.
EEG bands are delta 1 to 4, theta 4 to 8, alpha 8 to 12 and beta 12 to 30 Hz; HRV bands are LF 0.04 to 0.15 and HF 0.15 to 0.4 Hz.
The SDG model gives BtH and HtB values per channel and pair (Directional Brain-Heart Interplay Assessment).
For each channel and pair, a Wilcoxon signed-rank test compares preictal with postictal values, paired by seizure, at alpha 0.01, with a spatial cluster permutation correction at cluster size 2 (Statistical Analysis). It is two-sided, since Figure 1 colours both directions. The ten channels PN10 lacks are tested without its seizures.
OPEN DETAILS THAT COULD CHANGE THE OUTCOME, with the readings to run.
(1) Model version and power series. Reading A is the 2019 code (BHImodel.m, f538e7a), the version online when the paper appeared, fed with smoothed pseudo Wigner-Ville power of both EEG and HRV (the Introduction says a Wigner-Ville-based method extracts cortical and heartbeat dynamics), at 1 Hz with its default 15 s windows, the rate of its own example.
Reading B is the 2025 code as shipped (SDGM_LFHF.m, 99069a5), where EEG power is bandpower in 2 s windows and HRV power is smoothed pseudo Wigner-Ville, time-resolved (TV = 1), at 4 Hz, the only output rate at which its HRV frequency axis (built from FS_bhi, not FS_rri) is right for a 4 Hz series.
Reading A is the one the paper best supports.
(2) The value of a seizure for a 10-min window. The paper gives none for this test. Reading (i) is the median over time of the time-resolved estimates, the average it states for 1-min windows; reading (ii) is the single punctual estimate over the window (TV = 0), which only the 2025 code offers, so it is run with B.
(3) The cluster correction, for which only a citation (Friston et al., 1994) and the size are given. Reading (i) keeps a channel with p < 0.01 only when a neighbouring channel also has p < 0.01 with the same sign, a minimum cluster of 2; reading (ii) forms the same clusters and also compares their size with the null distribution from random swaps of preictal and postictal labels within seizures. The cluster level for (ii) is not stated, so 0.01, the paper's alpha, is used and 0.05 is shown. Neighbours are not defined; adjacent sites of the 10-10 layout are used and the list is printed.
(4) Which 38 seizures. The paper says only that PN12 is out and that data were limited. Reading (i) takes every seizure outside PN12 with both full 10-min windows inside its recording; reading (ii) also drops those whose windows contain another seizure, as the paper calls the windows interictal. The count is reported against 38 seizures and 13 subjects.
OPEN DETAILS SET TO A STANDARD CHOICE, each stated as such. FIR design and order; EEG reference (none is stated, so the recorded one); no EEG artifact rejection (none is stated); Wigner-Ville smoothing windows (MATLAB wvd defaults, as in SDGM_LFHF.m); an equivalent of the Kubios correction, with visual edits listed, as the paper lists none.
THIS CLAIM. "Most of the EEG derivations" is read as more than half, at least 15 of 29. Reproduced when, for each of LF to delta, LF to theta and LF to alpha, at least 15 channels are significant with preictal above postictal and none the other way. Partially reproduced when that holds for one or two of the three, or when all three have a significant preictal-higher cluster but fewer channels. Not reproduced otherwise.""",
quote="the HRV-LF component exhibits several significant brain regions, particularly on δ , θ , and α brain waves. It is noteworthy that they can be considered to be generalized, since most of the EEG derivations are involved",
stats=stat())

claim("fig1-htb-lf-theta-almost-all",
"The LF-to-theta heart-to-brain difference is significant at almost all of the EEG channels, although the seizures are focal.",
"Discussion, paragraph 4; Figure 1, third row, second map",
STD+"""The paper gives no count for "almost all". In Figure 1 the white area of this map covers about three right posterior electrodes, so the bar is set from the figure at no more than three exceptions. Reproduced when at least 26 of 29 channels are significant with preictal above postictal; partially reproduced for 15 to 25; not reproduced below that. The channels that are not significant are listed.""",
quote="significant differences were found in almost all the EEG derivations considered for the HtB LF → θ interaction",
stats=stat())

claim("fig1-htb-lf-beta-regions",
"The LF-to-beta heart-to-brain difference is confined to the right central and occipital regions and the left frontal area.",
"Results, paragraph 3 (HtB interplay); Figure 1, third row, fourth map",
STD+"""The paper does not list the channels of its regions. By electrode name, right central and occipital is read narrowly as C4 and O2, or broadly as C4, Fc2, Fc6, Cp2, Cp6 and O2; left frontal is read narrowly as Fp1, F3, F7 and F9, or broadly with Fc1 and Fc5 added. Reproduced when both regions hold at least one significant channel with preictal above postictal and the share of channels that are significant is higher inside the two regions together than outside. Partially reproduced when significant channels occur in only one of the two regions, or in both without that concentration. Not reproduced when neither has any.""",
quote="LF → β differences between preictal and postictal periods are located mainly in the right hemisphere (central and occipital regions), and in the left frontal area",
stats=stat())

claim("fig1-htb-lf-minimum-p",
"The smallest p values of the whole comparison, down to 4.07e-5, are found for LF to delta and LF to theta in the heart-to-brain direction.",
"Results, paragraphs 1 and 3; Figure 1 and its legend",
STD+"""Uses the uncorrected channel p values, as the colour scale of Figure 1 does. The text prints the minimum as "4.07 e ; five minimum detected", a garbled 4.07e-5. Reproduced when the smallest p value over all channels and all 16 pairs belongs to LF to delta or LF to theta; partially reproduced when it belongs to another pair but one of these two holds the second smallest pair minimum; not reproduced otherwise. The minimum is reported against 4.07e-5 and is not a target with a tolerance, since a p value this small moves by more than 10% when a single seizure differs.""",
quote="the HRV-LF component in HtB interplay shows the most diffuse significant differences, in terms of both brain waves and derivations, especially for the case LF → δ and LF → θ (where the minimum p values were detected)",
stats=stat(about="threshold of the test whose p values are compared"))

claim("fig1-htb-hf-less-spread",
"In the heart-to-brain direction, preictal to postictal differences are less spread for HRV high-frequency (HF) power than for LF power.",
"Results, paragraph 4; Figure 1, third and fourth rows",
STD+"""Spread is read from the maps as the number of significant channels. Reproduced when the number summed over the four EEG bands is smaller for HF than for LF; not reproduced otherwise. The counts for each band are reported.""",
quote="considering the HRV-HF component of the HtB interplay, significant differences between preictal and postictal periods are found to be less spread than the LF cases",
stats=stat())

claim("fig1-htb-hf-theta-right-posterior",
"The HF-to-theta heart-to-brain interplay is higher before than after seizures over the right posterior scalp.",
"Results, paragraph 4; Figure 1, fourth row, second map",
STD+"""The paper does not list the region's channels. By electrode name it is read narrowly as P4, O2 and T6, or broadly with Cp2 and Cp6 added. Reproduced when at least two of the region's channels are significant with preictal above postictal and the share of significant channels is higher inside the region than outside. Partially reproduced when this pair has a significant preictal-higher cluster that is not concentrated there. Not reproduced when it has none.""",
quote="Mainly they can be found in the HF → θ , located on the right posterior hemisphere",
stats=stat())

claim("fig1-htb-hf-alpha-frontal",
"The HF-to-alpha heart-to-brain interplay differs between preictal and postictal periods over frontal regions, with higher preictal values.",
"Results, paragraph 4; Figure 1, fourth row, third map",
STD+"""The paper does not list the region's channels. By electrode name it is read narrowly as Fp1, Fp2, F3, Fz, F4, F7, F8, F9 and F10, or broadly with Fc1, Fc2, Fc5 and Fc6 added. Reproduced when at least two frontal channels are significant with preictal above postictal and the share of significant channels is higher inside the region than outside. Partially reproduced when the pair has a significant preictal-higher cluster that is not concentrated there. Not reproduced when it has none.""",
quote="Looking at the HF → α case, significant differences can be found in the frontal regions",
stats=stat())

claim("fig1-htb-hf-delta-small-cluster",
"The HF-to-delta heart-to-brain interplay is higher before than after seizures at a small right central cluster of channels.",
"Figure 1, fourth row, first map",
STD+"""In the figure the red area covers about two neighbouring electrodes to the right of the midline, read as lying among Fc2, C4, Cp2 and Fc6. Reproduced when a significant preictal-higher cluster includes at least one of these channels and fewer than half of all channels are significant; partially reproduced when a cluster exists elsewhere or is widespread; not reproduced when there is none.""",
inferred="Read from the map in Figure 1; no sentence of the paper mentions this pair.",
stats=stat())

claim("fig1-bth-hf-central",
"Brain-to-heart interplay from delta and from theta activity to HRV HF power is higher before than after seizures, concentrated over central regions.",
"Results, paragraph 4; Figure 1, second row, first and second maps",
STD+"""The paper does not list the central channels. By electrode name they are read narrowly as C3, Cz and C4, or broadly with Fc1, Fc2, Fc5, Fc6, Cp1, Cp2, Cp5 and Cp6 added. Reproduced when, for both delta to HF and theta to HF, at least two central channels are significant with preictal above postictal and the share of significant channels is higher inside the region than outside. Partially reproduced when that holds for one of the two, or when both have a significant preictal-higher cluster that is not concentrated there. Not reproduced otherwise.""",
quote="such differences are exclusively related to the δ → HF and θ → HF cases, both concentrated in the central brain regions",
stats=stat())

claim("fig1-bth-alpha-beta-hf-none",
"Brain-to-heart interplay from alpha and from beta activity to HRV HF power does not differ between preictal and postictal periods.",
"Results, paragraph 4; Figure 1, second row, third and fourth maps",
STD+"""A claim of absence. Reproduced when no channel is significant after the cluster correction for alpha to HF or beta to HF; not reproduced when any is. The smallest p value and the median paired difference are given either way.""",
quote="such differences are exclusively related to the δ → HF and θ → HF cases",
stats=stat(rel=">"))

claim("fig1-bth-lf-none",
"Brain-to-heart interplay targeting HRV LF power does not differ between preictal and postictal periods for any EEG band or channel.",
"Results, paragraph 4; Figure 1, first row",
STD+"""A claim of absence. Reproduced when no channel is significant after the cluster correction for any of the four EEG bands to LF; not reproduced when any is. The smallest p value and the median paired difference are given either way.""",
quote="no significant difference is found between preictal and postictal periods for all the brain waves and EEG derivations considered in the brain-to-LF interplay",
stats=stat(rel=">"))

claim("fig1-beta-only-htb-lf",
"The EEG beta band shows few significant differences, and only in the heart-to-brain LF case.",
"Discussion, paragraph 4; Figure 1, fourth column",
STD+"""Reproduced when LF to beta (HtB) has at least one significant cluster, on fewer channels than each of LF to delta, LF to theta and LF to alpha, and the other three beta pairs (HF to beta, beta to LF, beta to HF) have no significant channel. Partially reproduced when the other three have none but LF to beta has none either, or is not the smallest of the LF pairs. Not reproduced when any of the other three has a significant channel.""",
quote="this is particularly evident for the β waves, which only showed a few significant differences in the HtB LF case",
stats=stat())

claim("fig1-htb-more-than-bth",
"Preictal to postictal differences are more extensive in the heart-to-brain direction than in the brain-to-heart direction.",
"Results, paragraph 4; Figure 1",
STD+"""Extent is read from the maps as the number of significant channels summed over the eight pairs of each direction. Reproduced when the heart-to-brain number is larger; not reproduced otherwise. The number of pairs with a significant cluster in each direction is reported too.""",
quote="the BtH cases show less significant differences than the HtB ones",
stats=stat())

claim("fig1-postictal-lower",
"Where interplay differs between the two periods, postictal values are lower than preictal ones.",
"Discussion, paragraph 2; Conclusion; Figure 1",
STD+"""Reproduced when there is at least one significant channel and every significant channel, over all 16 pairs, has preictal above postictal, as in Figure 1, which has no blue area. Partially reproduced when more than half do. Not reproduced otherwise. The sign is that of the signed-rank statistic.""",
quote="postictal interactions were notably lower than preictal ones, indicating a disruption in the BHI pattern following seizures",
stats=stat())

claim("fig1-right-lateralization",
"The preictal to postictal differences in brain-heart interplay lie primarily over the right hemisphere.",
"Results, paragraph 6 (end of the description of Figure 3); Figures 1 and 3",
STD+"""Hemisphere is by electrode name (even right, odd left, z left out; 13 channels each side). The paper runs no test of lateralization and does not say which maps it means. The readings are (a) the significant channels of all 16 pairs pooled and (b) those of HF to theta alone, the pair discussed just before the sentence. Reproduced when the right count is larger than the left under both, not reproduced when it is larger under neither; if they differ, both are shown and (a) is the one the general wording best supports.""",
quote="our results indicate that differences in BHI were primarily located on the right hemisphere",
stats=stat())

claim("fig2-long-windows-comparable",
"Alterations comparable to those of the 10-min analysis are found with windows of 5 min or more (5 and 7 min).",
"Results, paragraph 4; Figure 2 (5 min); Figure S1a (7 min)",
STD+"""The standard test is repeated with 5-min and 7-min windows. The paper does not say where a shorter window sits; it is read as adjacent to the seizure, ending at onset or starting at offset, like the 10-min one. Which seizures were used is not stated either; the 10-min set is used, and the seizures that newly qualify are added as a variant. "Comparable" is read from Figures 1, 2 and S1a as the pairs significant in all three, which are delta to HF, theta to HF, LF to delta, LF to theta and LF to alpha. Reproduced when each of the five has a significant preictal-higher cluster at both lengths and no brain-to-LF pair has a significant channel. Partially reproduced when, at both lengths, at least one of the two brain-to-HF pairs and one of the three LF-to-brain pairs do. Not reproduced otherwise.""",
quote="we found that comparable alterations in BHI can be observed through 5-min windows or more, as reported in Figure 2",
stats=stat(n="number of seizures for windows other than 10 min not stated"))

claim("figs1-short-windows-weaker",
"Differences in brain-heart interplay are less pronounced with windows shorter than 5 min (3, 2 and 1 min).",
"Results, paragraph 4; Figure S1b to S1d",
STD+"""The standard test is repeated with 3-, 2- and 1-min windows, placed and with seizures chosen as in fig2-long-windows-comparable. "Less pronounced" is read from the maps as fewer significant channels, summed over the 16 pairs. Reproduced when each of the three short windows has fewer than each of the 5-, 7- and 10-min windows; partially reproduced when that holds for one or two of the three; not reproduced otherwise.""",
quote="BHI differences were less pronounced for windows shorter than 5 min",
stats=stat(n="number of seizures for windows other than 10 min not stated"))

claim("figs1-direction-consistent",
"The main functional direction of the brain-heart interplay differences stays the same across window lengths from 10 min down to 1 min.",
"Results, paragraph 4; Figures 1, 2 and S1",
STD+"""Run at 10, 7, 5, 3, 2 and 1 min, as in fig2-long-windows-comparable. The paper does not say what "main functional direction" means. The readings are (a) that heart-to-brain has more significant channels than brain-to-heart at every length and (b) that every significant channel has preictal above postictal at every length. "Functional direction" is used elsewhere in the paper for heart-to-brain against brain-to-heart, which supports (a), while the maps of Figure S1b and S1d appear to fit (b) and not (a). Under a reading, reproduced when it holds at all six lengths, partially reproduced at four or five, not reproduced below. Both are shown.""",
quote="The main functional direction of BHI remained consistent across varying time windows, supporting the robustness of our findings based on the SDG method",
stats=stat(n="number of seizures for windows other than 10 min not stated"))

claim("fig3-theta-hf-preictal-higher",
"In the minute-by-minute course, theta-to-HF brain-to-heart interplay is higher in every preictal minute than in the postictal minutes, most clearly over the central scalp.",
"Results, paragraph 6; Figure 3, first row; Discussion, paragraph 4",
"""THE TIME COURSE, used by the other Figure 3 claims. From the Methods (Statistical Analysis, paragraph 2), each 10-min window is cut into ten 1-min windows, the interplay value of each is the median over time, the values of each seizure are z-scored, and the z-scores are averaged over the 38 seizures, per channel and pair. The five minutes before onset and the five after offset are shown (Results). Interplay is computed as in the standard test (criterion of fig1-htb-lf-widespread, readings A and B, time-resolved).
Open is which ten values the z-score spans, "the ten 1-min window BHI averages related to each seizure". The readings are (a) the ten displayed, five preictal and five postictal; (b) all twenty; (c) the ten of each period apart. Reading (c) sets the preictal and postictal means equal by construction, so it cannot carry a comparison between the periods and is shown as a variant only. The average over seizures is taken as the mean.
The paper judges the maps by eye. They are summarised here by the mean over all channels, with the mean over the central channels (narrow and broad lists of fig1-bth-hf-central) as a second reading, as the text says the trend is enhanced there.
THIS CLAIM. Reproduced when each of the five preictal minutes is above each of the five postictal minutes. Partially reproduced when the preictal mean is above the postictal mean but some minutes overlap. Not reproduced otherwise.""",
quote="It is notable that the preictal values are consistently higher than the postictal ones. This trend is enhanced on the central region of the scalp")

claim("fig3-theta-hf-time-course",
"Theta-to-HF interplay is highest 5 to 3 min before the seizure, then falls, is low in the first postictal minute, rebounds in the second and stays low from the third.",
"Results, paragraph 6; Figure 3, first row",
"""Uses the time course and readings of fig3-theta-hf-preictal-higher. Three parts are checked. (1) The mean of minutes -5 to -3 is above the mean of minutes -2 and -1. (2) Minute +1 is below every preictal minute. (3) Minute +2 is above minute +1 and above each of minutes +3 to +5. Reproduced when all three hold, partially reproduced when one or two do, not reproduced when none does.""",
quote="the higher values are detected in the first 3 min (i.e., from 5 to 3 min before seizure), then a decrease starts and the first postictal minute highlights lower values. After a rebound 2 min after the seizure, from the third postictal minute on, θ → HF BHI estimates remain low")

claim("fig3-lf-delta-time-course",
"LF-to-delta heart-to-brain interplay is lower in the postictal than in the preictal minutes, peaks in the last two minutes before the seizure and shows no early postictal rebound.",
"Results, paragraph 6; Figure 3, second row",
"""Uses the time course and readings of fig3-theta-hf-preictal-higher, with the mean over all channels. Three parts are checked. (1) The mean of the five preictal minutes is above the mean of the five postictal minutes. (2) The two highest of the ten minutes are -2 and -1. (3) No rebound, read as neither minute +1 nor +2 being above the preictal mean. Reproduced when all three hold, partially reproduced when (1) holds with one or none of the others, not reproduced when (1) fails. The text also says values "consistently decrease in the postictal windows leading up to the seizure events", while the Discussion speaks of "a constant increase" for this pair; the sentences conflict, so that trend is reported and not judged.""",
quote="the postictal windows exhibit lower BHI values compared with the preictal ones. Specifically, the highest values can be found in the preictal periods in the last two time windows (from 2 min to the seizure), and no initial rebound during the first windows of the postictal periods is detected")

claim("fig3-hf-theta-near-seizure",
"For HF-to-theta heart-to-brain interplay the preictal to postictal difference is greatest close to the seizure, from the last three preictal minutes to the second postictal minute.",
"Results, paragraph 6; Figure 3, third row",
"""Uses the time course and readings of fig3-theta-hf-preictal-higher, with the mean over all channels, and the right posterior channels of fig1-htb-hf-theta-right-posterior as a second reading, as the text places the highest values in the central-posterior right hemisphere. The near difference is the mean of minutes -3 to -1 minus the mean of minutes +1 and +2; the far difference is the mean of minutes -5 and -4 minus the mean of minutes +3 to +5. Reproduced when the near difference is positive and larger than the far one; partially reproduced when it is positive but not larger; not reproduced when it is not positive.""",
quote="the most evident difference between preictal and postictal phases can be found close to the seizure events: from last 3 preictal minutes to the second postictal window".replace(": ",": ") if False else "the most evident difference between preictal and postictal phases can be found close to the seizure events ... from last 3 preictal minutes to the second postictal window")

claim("fig3-hf-theta-recovery",
"From 3 min after the seizure, postictal interplay tends to return to the preictal level, especially over the left and right temporal lobes.",
"Results, paragraph 6, last sentence; Figure 3, third row",
"""Uses the time course and readings of fig3-theta-hf-preictal-higher. The sentence closes the account of HF to theta and does not name a pair, so it is read as (a) HF to theta, which the figure supports, with (b) the three pairs of Figure 3 shown as a variant, since the text says theta to HF stays low from the third minute. The temporal channels, not listed in the paper, are taken by name as T3, T4, T5 and T6. No test is given. Reproduced when the mean of minutes +3 to +5 is closer to the preictal mean (minutes -5 to -1) than the mean of minutes +1 and +2 is, both over all channels and over the temporal channels. Partially reproduced when it holds for one of the two. Not reproduced otherwise.""",
quote="during the postictal phase, BHI values tend to be at the same level of the preictal ones starting 3 min after the seizure events, especially on the left and right temporal lobe")

FAR="""The far period is 1 hour before the first seizure of each recording. Open is whether the period ends or starts 1 hour before onset, and both are run. Also open is how the events are counted, as (a) one per recording or (b) one per seizure, reusing the far period of its recording; the reading whose count is nearer the paper's {n} is the better supported, and both are shown. """
claim("figs3-surrogate-none",
"Two 5-min interictal windows separated by 1 min, taken 1 hour before the first seizure of a recording, do not differ in brain-heart interplay for any pair.",
"Results, paragraph 7; Figure S3",
STD+"""It compares two 5-min windows with 1 min between them, the first in the place of the preictal window. """+FAR.format(n=28)+"""A claim of absence. Reproduced when no channel is significant after the cluster correction for any of the 16 pairs; not reproduced when any is. The smallest p value is given either way.""",
quote="The 5-min windows were separated by 1 min to simulate a surrogate ictal event. Notably, no statistical differences were identified in this case",
stats=stat(rel=">",n="28 events"))

claim("figs4a-far-vs-preictal-limited",
"Interplay in a 10-min interictal window 1 hour before the first seizure differs little from that in the preictal window.",
"Results, paragraph 7; Figure S4a",
STD+"""It compares the far 10-min window with the preictal 10-min window. """+FAR.format(n=25)+"""The paper does not quantify "limited". Figure S4a has one pair (HF to delta) with a small cluster of about two channels and fifteen pairs with none. Reproduced when at most one pair has a significant cluster and it covers fewer than half of the channels; partially reproduced when more pairs do but fewer channels are significant than for the far against postictal comparison; not reproduced otherwise.""",
quote="The findings indicated limited BHI differences between preictal and interictal periods",
stats=stat(n="25 events"))

claim("figs4b-far-vs-postictal-several",
"Interplay in a 10-min interictal window 1 hour before the first seizure is higher than in the postictal window for several pairs.",
"Results, paragraph 7; Figure S4b",
STD+"""It compares the far 10-min window with the postictal 10-min window. """+FAR.format(n=25)+"""In Figure S4b six pairs have red areas (delta to LF, delta to HF, theta to HF, LF to delta, LF to alpha, LF to beta) and none is blue. "Several" is read as three or more. Reproduced when at least three pairs have a significant cluster with far above postictal, and more channels are significant than for far against preictal; partially reproduced when one or two pairs do, with more channels than for far against preictal; not reproduced otherwise. Which of the six pairs recur is reported.""",
quote="several differences emerged between interictal and postictal periods",
stats=stat(n="25 events"))
open("claims/frassineti-2024.yaml","w").write(HEAD+"".join(out))
EOF
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/frassineti-2024.yaml paper/*.txt; grep -niE 'rather|—' claims/frassineti-2024.yaml; git status --short; python -c "
import yaml;d=yaml.safe_load(open('claims/frassineti-2024.yaml'))['claims'];print(len(d),sum('quote' in c for c in d),sum('statistics' in c for c in d),sum('criterion' in c for c in d))"; sed -n 38,125p claims/frassineti-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

Two fixes needed: the Results paragraph numbers are one too high, because I had counted a legend as a paragraph, and one statement says "confined to" where the paper says "mainly".

**Agent calls Bash**

```bash
python3 - <<'EOF'
import os,re
p=os.environ['TMPDIR']+'/gen.py'; s=open(p).read()
s=s.replace("Results, paragraphs 1 and 3","Results, paragraphs 1 and 2")
s=re.sub(r"Results, paragraph (\d)",lambda m:f"Results, paragraph {int(m[1])-1}",s)
s=s.replace("difference is confined to the right central","difference lies mainly over the right central")
s=s.replace("8(2), 541-557,","volume 8(2), from page 541,")
s=s.replace("sets the preictal and postictal means equal by construction","sets the means of the two full 10-min periods equal by construction")
s=s.replace("THIS CLAIM. \"Most of","When the readings of (1) to (4) disagree, the rule for open details in docs/protocol.md (Reader, step 3) applies, and every result is shown.\nTHIS CLAIM. \"Most of")
open(p,'w').write(s)
EOF
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/frassineti-2024.yaml paper/*.txt; grep -n 'source:' claims/frassineti-2024.yaml; grep -niE 'rather|—|557' claims/frassineti-2024.yaml; head -8 claims/frassineti-2024.yaml; sed -n '/id: fig3-theta-hf-preictal/,$p' claims/frassineti-2024.yaml; rm -rf $TMPDIR/code $TMPDIR/fig
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/frassineti-2024.yaml` with 26 claims. The checker reports 0 problems, and nothing was committed. I did not look at the dataset's data or files.

## Text read
- **Paper:** the version of record from PubMed Central (PMC11168720), main text and Methods, plus the supplement PDF (Figures S1 to S4).
- **Figures:** the main PDF was not supplied, so I read Figures 1 to 3 as images from Europe PMC.
- **Code:** the repository the paper links to returns 404. I read the same author's `Brain-Heart-Interaction-Indexes` instead, at `f538e7a` (2019) and `99069a5` (2025, after the paper). It holds only the brain-heart model, with none of the paper's preprocessing, statistics or figure code. The two versions differ in scaling and constants.

## Claims

| | Count |
|---|---|
| Claims | 26 |
| With a quote | 25 |
| Inferred from a figure only (`fig1-htb-hf-delta-small-cluster`) | 1 |
| With statistics | 21 |
| With a criterion | 26 |
| With expected values | 0 |

The five Figure 3 claims have no statistics because the paper reports no test for them. No claim has expected values because the paper reports no effect sizes.

## Details the paper leaves open
The shared test is written out once, in the criterion of `fig1-htb-lf-widespread`.

| Open detail | Readings named |
|---|---|
| Model version and power estimate | 2019 code with Wigner-Ville power for both signals at 1 Hz (best supported), or the 2025 code as shipped at 4 Hz |
| Value for a 10-min window | median over time, or a single estimate over the window (2025 code only) |
| Cluster correction | at least 2 neighbouring significant channels, or that plus a permutation test on cluster size |
| Which 38 seizures | both full windows recorded, or also no other seizure inside them |
| Z-score span (Figure 3) | the ten minutes displayed, or all twenty; each period separately is a variant only |
| Far window and event counts (28 and 25) | ends or starts 1 hour before the seizure; one event per recording or per seizure |
| "Main functional direction" | heart-to-brain exceeds brain-to-heart, or preictal exceeds postictal |
| Right lateralization | all 16 pairs pooled, or HF to theta alone |
| Scalp regions | narrow and broad channel lists for most; one list for temporal channels |

- **Standard choices:** FIR design, EEG reference, no EEG artifact rejection, Wigner-Ville smoothing and an equivalent of the Kubios correction are marked as standard choices.
- **Cut-offs for the second reader to check:** the paper gives no numbers for "most", "almost all", "limited", "several" or "concentrated". I set those cut-offs from its wording and figures, and the partial-reproduction rules are also mine.

## Missing from the paper
- **Not given:** the list of included seizures, the visual ECG edits, per-channel p values, the seizure counts for the other window lengths, and the linked code.
- **Garbled minimum p value:** the text prints "4.07 e ; five", which I read as 4.07e-5. It is reported for comparison, not used as a target.
- **Conflicting LF-to-delta trend:** the Results say it decreases and the Discussion says it increases, so that trend is reported but not judged.

## End of run

20 turns, 4 minutes, $1.68 at API prices, result: success.
