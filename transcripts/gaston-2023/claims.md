# gaston-2023 · claims · run 52634503863

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls paper claims tools; wc paper/*.txt; cat docs/protocol.md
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
ls -la paper; wc paper/*.txt; wc docs/protocol.md; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol_a_00084.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/gaston-2023.yaml; ls papers | head; grep -rl "ds004276\|gaston-2023" --include=* . 2>/dev/null | grep -v node_modules | head; cat .gitignore
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1162/nol_a_00084
title: Auditory Word Comprehension Is Less Incremental in Isolated Words
datasets:
- archive: openneuro
  id: ds004276
  relation: primary
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
./paper/10.1162-nol_a_00084.txt
./.git/index
./targets/openneuro.json
[... 55 more lines not kept]
```

**Agent**

The text is complete and cites no supplement. Next, the paper's code on OSF.

**Agent calls Bash**

```bash
cd $TMPDIR; for i in "nodes/u56ea/" "nodes/u56ea/files/" "nodes/u56ea/files/osfstorage/?page[size]=100" "nodes/u56ea/children/" "nodes/u56ea/wikis/" "nodes/u56ea/files/github/"; do echo "== $i"; curl -sgL --max-time 60 "https://api.osf.io/v2/$i" | head -c 6000; echo; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://api.osf.io/v2/wikis/kunjy/content/; echo; for f in 5eef717b145b1a0169531a14 5eef71896598280144cf8a7e; do curl -sgL "https://api.osf.io/v2/nodes/u56ea/files/osfstorage/$f/?page[size]=100" | python3 -I -c "
import json,sys
for d in json.load(sys.stdin)['data']: a=d['attributes'];print(a['materialized_path'],a['size'],a['kind'],a['current_version'],d['links'].get('download'))"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q https://github.com/christianbrodbeck/TRF-Tools trf; cd trf; git log -1 --format='%H %ad'; git log --format='%h %ad %s' --date=short --since=2021-01-01 --until=2023-02-01 | head -60; git tag | tail; git ls-files | grep -v -i '\.png' | head -150; grep -rniE "single.?word|mald|gaston|u56ea|cohort" --include=* . -l | grep -v '^./.git/' | head -30
cd ..; for i in xthmu j7ufc kzfmu 3fhpj; do curl -sL https://osf.io/download/$i/ -o $i.txt; done; cat kzfmu.txt; head -c 1500 xthmu.txt; echo; head -5 j7ufc.txt; head -c 5000 3fhpj.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; for q in "gaston+brodbeck+trf" "Brodbeck+Appleseed" "user:christianbrodbeck"; do curl -sg "https://api.github.com/search/repositories?q=$q&per_page=60" | python3 -I -c "
import json,sys
for r in json.load(sys.stdin).get('items',[]): print(r['full_name'],r['description'])"; done; curl -sL https://api.crossref.org/works/10.1162/nol_a_00084 | python3 -I -c "
import json,sys
m=json.load(sys.stdin)['message'];print(m.get('relation'),m.get('volume'),m.get('issue'),m.get('page'))
for r in m['reference']:
  s=str(r)
  if 'rodbeck' in s: print(s)"
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/trf; git checkout -q $(git rev-list -1 --before=2022-09-24 HEAD); git log -1 --format='%H %ad'; cat trftools/dictionaries/_dict.py trftools/dictionaries/_subtlex.py trftools/neural/_edge_detector.py | head -400; grep -nE "def |smooth|tail|metric|samples|pmin|tfce|mask|partitions|0\.005|basis|delta|error|filter_x|tstop" trftools/pipeline/_experiment.py | head -500
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/efb6b890-e43b-4266-af14-bca93a5ecaae/tool-results/bxpjurql6.txt

Preview (first 2KB):
238081a43f05d333b723bca9d3f5373c3c1c8a0a Fri Jun 17 16:17:24 2022 -0400
# Author: Christian Brodbeck <[removed: an e-mail address]>
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Dict, Generator, Union

from ._arpabet import STRIP_STRESS_MAP
from ._utils import download


PathArg = Union[Path, str]
# Index before which to split phonemes
APOSTROPHE_I = {
    'D': -1,  # YOU'D -> Y UW / D
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trf; cat trftools/roi/_roi.py trftools/roi/_froi.py; cat trftools/pipeline/_predictor.py | head -330; cat README.md doc/pipeline.rst | head -330; cat trftools/sklearn/_decomposition.py | head -120
```

```
cat: trftools/roi/_roi.py: No such file or directory
cat: trftools/roi/_froi.py: No such file or directory
# Author: Christian Brodbeck <[removed: an e-mail address]>
from itertools import chain
from pathlib import Path
from typing import Literal

from eelbrain import load, Categorial, Dataset, Factor, NDVar, UTS, Var, combine, epoch_impulse_predictor, event_impulse_predictor, resample
from eelbrain._experiment.definitions import typed_arg
import numpy

from .._ndvar import pad, shuffle
from ._code import NDVAR_SHUFFLE_METHODS, Code


def t_stop_ds(ds: Dataset, t: float):
    "Dummy-event for the end of the last step"
    t_stop = ds.info['tstop'] + t
    out = {}
    for k, v in ds.items():
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trf; ls -R trftools | head -70; cat trftools/dictionaries/_subtlex.py trftools/neural/_edge_detector.py; grep -nE "def |smooth|tail|metric|samples|pmin|tfce|mask" trftools/pipeline/_experiment.py | sed -n 1,330p
```

```
trftools:
__init__.py
_ndvar.py
_numpy_funcs.py
_sound.py
_utils.py
align
dictionaries
neural
notebooks
pipeline

trftools/align:
__init__.py
_text.py
_textgrid.py

trftools/dictionaries:
__init__.py
_arpabet.py
[... 467 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/trf; grep -n "def load_model_test" -A170 trftools/pipeline/_experiment.py; grep -n "class TRFExperiment\|class NCRFExp" -A95 trftools/pipeline/_experiment.py | head -260
```

```
1927:    def load_model_test(
1928-            self,
1929-            x: ComparisonArg,
1930-            tstart: float = 0,
1931-            tstop: float = 0.5,
1932-            basis: float = 0.050,
1933-            error: str = 'l1',
1934-            partitions: int = None,
1935-            samplingrate: int = None,
1936-            mask: str = None,
1937-            delta: float = 0.005,
1938-            mindelta: float = None,
1939-            filter_x: FilterXArg = False,
1940-            selective_stopping: int = 0,
1941-            cv: bool = False,
1942-            data: DataArg = DATA_DEFAULT,
1943-            backward: bool = False,
1944-            permutations: int = 1,
1945-            metric: str = 'z',
1946-            smooth: float = None,
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q https://github.com/christianbrodbeck/cohort-model cohort; cd cohort && git log --format='%H %ad' | head -3; git ls-files | head -40; cat README* | head -60; cd ..; curl -sL "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.nvx0k6dv0" | head -c 5000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.nvx0k6dv0" | python3 -I -c "import json,sys;print(json.load(sys.stdin)['usageNotes'])"; sed -n 25,110p trf/trftools/pipeline/_experiment.py; sed -n 747,770p trf/trftools/pipeline/_experiment.py; sed -n 795,850p trf/trftools/pipeline/_experiment.py; sed -n 2097,2192p trf/trftools/pipeline/_experiment.py; grep -n "tail" trf/trftools/pipeline/_model.py | head -40; cat cohort/cohort/lexicon/_lexicon.py | grep -n "def surprisal\|def entropy\|log\|/ len\|prior" ; ls trf/trftools/_sound.py && grep -n "def gammatone_bank" -A60 trf/trftools/_sound.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.7554/eLife.72056&format=json" | head -c 800; echo; P=$(curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.7554/eLife.72056&format=json" | grep -o 'PMC[0-9]*' | head -1); curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/$P/fullTextXML" -o elife.xml; python3 -I - elife.xml <<'E'
import re,sys,html
t=open(sys.argv[1]).read();t=re.sub(r'</p>','\n',t);t=html.unescape(re.sub(r'<[^>]+>','',t))
for l in t.split('\n'):
  if re.search(r'one-tailed|two-tailed|superior temporal gyrus \(|Desikan|posterior 2/3|aparc|gammatone|log-transf|delta|GitHub|github|pronunciation|SUBTLEX|proportion of the|variability explained',l) and len(l)<4000: print('*',l.strip()[:3000])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "TAIL\b" -A8 trf/trftools/pipeline/_model.py | head -30; sed -n 200,240p cohort/cohort/lexicon/_lexicon.py; sed -n 540,640p cohort/cohort/lexicon/_lexicon.py
python3 -I - elife.xml <<'E'
import re,sys,html
t=open(sys.argv[1]).read();t=re.sub(r'</p>','\n',t);t=html.unescape(re.sub(r'<[^>]+>','',t))
for l in t.split('\n'):
  if re.search(r'^\s*(Model comparisons|Word context|Deconvolution|Mass-univariate|Because each|.*tail)|log.?2|threshold-free',l) and len(l)<5000: print('*',l.strip()[:3500])
E
```

```
60:TAIL = {'>': 1, '=': 0, '<': -1}
61-
62-
63-@dataclass(frozen=True)
64-class ModelTerm:
65-    stimulus: str
66-    code: str
67-    shuffle_index: Union[int, slice] = None
68-    shuffle: str = None
--
530:        tail = TAIL[self.operator]
531-        return Comparison(x, x0, tail, public_name)
532-
533-
534-@dataclass
535-class OmitComparison(ComparisonSpec):
536-    x_omit: Model
537-
538-    def initialize(
--
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - xthmu.txt <<'E'
import csv,sys
r=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'));print(len(r),sum(int(x['NumPhones']) for x in r),sum(int(x['NumSylls'])==1 for x in r))
E
ls -d claims/* | wc -l; pip list 2>/dev/null | grep -i -E "yaml|jsonschema"; python3 - <<'E'
from math import sqrt
# check t and p
try:
  from scipy import stats
  print(2*stats.t.sf(2.42,28),2*stats.t.sf(2.42,17),2*stats.t.sf(2.80,28),2*stats.t.sf(5.06,17),2*stats.t.sf(3.67,28))
except Exception as e: print(e)
E
```

```
1000 4889 436
712
fastjsonschema            2.22.3
jsonschema                4.26.0
jsonschema-specifications 2025.9.1
PyYAML                    6.0.5
No module named 'scipy'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "class OmitComparison" -B12 -A45 trf/trftools/pipeline/_model.py | grep -n "operator\|class\|tail"; grep -n "operator" trf/trftools/pipeline/_model.py | head -40
python3 -I - xthmu.txt <<'E'
import csv,sys,re
r=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
print(sum(len(re.findall(r'\d',x['Pronunciation']))==1 for x in r))
print([(x['Item'],x['Pronunciation'],x['NumSylls']) for x in r if len(re.findall(r'\d',x['Pronunciation']))!=int(x['NumSylls'])][:20])
E
git clone -q --depth 1 --branch v0.34 https://github.com/Eelbrain/Eelbrain eel 2>&1 | tail -1; (cd eel && git log -1 --format='%H %ad'; grep -rn "proportion_explained" eelbrain/_trf/*.py | head; grep -n "selective_stopping" -A6 eelbrain/_trf/boosting.py | head -60; grep -rn "delta : \|delta:" -A4 eelbrain/_trf/boosting.py | head -20; grep -n "class SubParc" -A40 eelbrain/_experiment/parc.py; grep -n "def split" -A30 eelbrain/_mne.py | head -60; grep -n "class TTestRelated" -A35 eelbrain/_stats/testnd.py)
grep -rn "with_inputs" -B12 ../../dev/null 2>/dev/null; true
```

**Agent calls Bash**

```bash
grep -lE "temporal response function|mTRF" claims/*.yaml | head; for f in $(grep -lE "temporal response function|mTRF" claims/*.yaml | head -4); do head -60 $f; grep -n "data: " $f | sort -k2 | uniq -c -f1; done
```

```
5:527-        public_name = f"{self.x.name} {self.operator} {self.x0.name}"
8:530-        tail = TAIL[self.operator]
9:531-        return Comparison(x, x0, tail, public_name)
12:534-@dataclass
13:535:class OmitComparison(ComparisonSpec):
33:555-@dataclass
34:556-class Omit2Comparison(ComparisonSpec):
36:558-    operator: str
44:566-        public_name = f"{self.x.name} +@ {self.x1_omit.name} {self.operator} {self.x0_omit.name}"
54:576-        return Comparison(x1, x0, TAIL[self.operator], public_name)
57:579-@dataclass
58:580-class AddComparison(ComparisonSpec):
519:    operator: str
527:        public_name = f"{self.x.name} {self.operator} {self.x0.name}"
530:        tail = TAIL[self.operator]
558:    operator: str
566:        public_name = f"{self.x.name} +@ {self.x1_omit.name} {self.operator} {self.x0_omit.name}"
576:        return Comparison(x1, x0, TAIL[self.operator], public_name)
605:    operator: str
613:        public_name = f"{self.x.name} +@ {self.x1_add.name} {self.operator} {self.x0_add.name}"
[... 123 more lines not kept]
```

```
claims/holtze-2022.yaml
# Claims for Holtze, Rosenkranz, Jaeger, Debener & Mirkovic (2022), Frontiers in Neuroscience,
# "Ear-EEG Measures of Auditory Attention to Continuous Speech", doi:10.3389/fnins.2022.869426.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The published article, as JATS text from Europe PMC (PMC9111016): main text, Methods and
# figure legends, with the supplement (Data_Sheet_1.docx: Supplementary Figures 1 to 4, legends and
# images). No PDF and no images of the main figures were available to this run.
#
# Code read. https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, tag v1.1, commit
# 95debb08b6d5f10bfefcde0386f19cc1997e9394, archived as doi:10.5281/zenodo.6379903 (the DOI the paper
# gives). It holds the MATLAB pipeline from the archived recordings to every figure, and no stored
# results. It does not hold the block selection of the Jaeger participants, the 54 and 70 ms delay
# correction, or the correlation of envelope tracking with entropy within participants. Files are
# cited below without their prefix "bjh_". Also read: mTRF-Toolbox v2.1 (mTRFattncrossval.m,
# mTRFpartition.m), which the Methods name.
# The dataset's files were not looked at. Its title and the description quoted in
# papers/match/openneuro-ds004015.yaml were.
#
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/eel; sed -n 335,375p eelbrain/_trf/_boosting.py; grep -n "selective_stopping\|delta" eelbrain/_trf/_boosting.py | head -50; grep -n "    selective_stopping :" -A6 eelbrain/_trf/_boosting.py; sed -n 534,552p ../trf/trftools/pipeline/_model.py; grep -n "xhemi" ../trf/trftools/pipeline/_experiment.py | sed -n 1,6p; ls -l ../elife.xml; grep -n "source localization\|data: with_inputs" -B12 ~/work/encore-registry/encore-registry/claims/holtze-2022.yaml | sed -n 1,40p
```

```
# convolution
            for i_y in range(n_y):
                for start, stop in segments:
                    convolve_jit(h_array[i_y], x_data.data[:, start:stop], y_pred[i_y, start:stop], h_i_start, h_i_stop)
        # package output
        dims = [*y_dims, x_data.time_dim]
        shape = [len(dim) for dim in dims]
        if x_data.case_to_segments:
            dims = (Case, *dims)
            shape.insert(-1, x_data.n_cases)
        y_pred = y_pred.reshape(shape)
        if x_data.case_to_segments:
            y_pred = np.rollaxis(y_pred, -2)
        if name is None:
            name = self.y
        return NDVar(y_pred, dims, name, self._y_info)

    @LazyProperty
    def proportion_explained(self):
        return 1 - (self.residual / self._variability)
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/gaston-2023.yaml <<'EOF'
# Claims for Gaston, Brodbeck, Phillips & Lau (2023), Neurobiology of Language 4(1), 29-52,
# "Auditory Word Comprehension Is Less Incremental in Isolated Words", doi:10.1162/nol_a_00084.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The published article as served by PubMed Central (PMC10205071, JATS flattened to text):
# main text, Methods and figure legends. The article cites no supplement. No PDF and no figure images
# were available, so nothing here is read off a figure. The bioRxiv preprint (2021.09.09.459631) was
# not read.
#
# Code read. The article points to https://osf.io/u56ea/ for its analysis code. That page holds the
# stimulus table (item_data_from_MALD.txt), the probe list (probes.txt) and the two Presentation
# scripts. Its wiki sends the reader for the analysis code to
# https://github.com/christianbrodbeck/TRF-Tools, read at commit
# 238081a43f05d333b723bca9d3f5373c3c1c8a0a (2022-06-17, the state of the default branch when the wiki
# was last edited, 2022-09-23). TRF-Tools is a general toolbox. It holds no script of this study: no
# experiment definition, no list of model names or parameters, no participant list, no ICA selection,
# no cohort calculation and no stored result. Its defaults are cited below as "the code". Also read:
# Eelbrain v0.34 (commit dc8b464d9a649abfc649860fd46dfdc31e35ef0e), the version the Methods name, and
# the Methods of Brodbeck et al. (2022b, eLife 11:e72056, PMC8830882), to which this paper refers
# for the continuous-speech data ("eLife 2022" below). github.com/christianbrodbeck/cohort-model
# (commit d1d83dff43c5b2b5f32a3dd8298007ed030b49ce, 2025) is a later package by the same author that
# this paper does not link. It is mentioned only as support for a reading.
# The dataset's files were not looked at.
#
# Data the paper used, as it reports them.
# Single words (the paper's own recordings, OpenNeuro ds004276 v1.0.0). MEG from 24 right-handed native
# English speakers, 160-channel axial gradiometer system (KIT), 1000 Hz, online 60 Hz notch and 200 Hz
# low-pass. One was excluded for fatigue and a lost earbud, three for low probe accuracy, two for
# magnetic noise, leaving 18. One session of about 17 min each: 1,000 monomorphemic spoken words from the
# MALD database (4,889 phonemes, 453 monosyllabic and 547 multisyllabic words by the paper's count),
# 267 ms between trials, with 97 visual semantic relatedness probes answered by button (left hand No,
# right hand Yes). Also needed: digitized head shapes and five marker coils before and after, 2 min
# of empty room data, the trial order, the word onsets and the button presses.
# Continuous speech (Brodbeck et al. 2022a, Dryad doi:10.5061/dryad.nvx0k6dv0, not in this dataset).
# MEG from 12 participants, same scanner, 47 min of a nonfiction audiobook (27,810 phonemes). One
# participant took part in both experiments.
# Outside inputs of every predictor of the single-word models: MALD recordings and forced alignments
# (Tucker et al. 2019), SUBTLEX-US word frequencies (Brysbaert & New 2009), the CMU Pronouncing
# Dictionary (Weide 1994), and the FreeSurfer fsaverage brain. Claims that use them are with_inputs.
#
# Methods common to several claims, and details left open. The criteria refer to these by name.
# D numbers are details that the paper and its code do not fix.
#
# PREP (Methods, Data Preprocessing). Head shape co-registered to fsaverage by fiducials, then ICP with
#   rotation, translation and three-axis scaling. Flat channels removed; temporal signal space
#   separation with a 10 s buffer; band-pass 1 to 40 Hz (mne-python defaults); extended infomax ICA,
#   artifact components removed; low-pass 20 Hz; cropped from 1 s before the first word to 2 s after
#   the last; 100 Hz. Noise covariance from 2 min of empty room data. Source space ico-4 on the white
#   matter surface (2,562 per hemisphere), orientation fixed perpendicular, regularized minimum
#   norm, lambda 1/6, signed currents. Sources limited to the temporal, frontal and parietal lobes
#   (Introduction, last paragraph; Figure 2B).
#   D1, which ICA components were removed. Chosen by hand from topography and time course, with no
#     list. The components cannot be recovered. Use a documented selection of ocular and cardiac
#     components, as an assumption, and show the result without ICA as a variant.
#   D2, which recordings are the 18. The paper gives the rules and not the identifiers. The first and
#     the two noise exclusions have no numeric rule. Readings: (a) the archive's own list of included
#     participants, if it gives one; (b) the accuracy rule applied to whoever is archived.
#   The parcels excluded are drawn in Figure 2B and not listed. eLife 2022 names them for the same
#   lab's analysis: occipital lobe, insula and midline structures, by the aparc parcellation.
#
# PRED (Methods, Predictors for neural data). One time series at 100 Hz over the whole recording, probe
#   trials as silence. (1) Gammatone spectrogram, 256 channels, 20 to 5000 Hz in ERB space, binned
#   into 8 bands. (2) Onset spectrogram from the 256 channels by the edge detector of Brodbeck et al.
#   (2020) (code: trftools/neural/_edge_detector.py), 8 bands. (3) Word onsets, unit impulses. (4)
#   Phoneme onsets, unit impulses at all phonemes that are not word onsets. (5) Phoneme surprisal and
#   (6) cohort entropy, impulses at every phoneme including the first, scaled by the value. Phoneme
#   times from the MALD alignments. Surprisal is -log2 of the probability of the phoneme given the
#   preceding phonemes of the word; entropy is the Shannon entropy in bits over the cohort after
#   the current phoneme (Introduction, Phoneme Surprisal and Cohort Entropy). Cohorts from a
#   dictionary of CMU pronunciations with SUBTLEX frequencies, plus missing stimulus pronunciations.
#   D3, the lexicon. Not stated: whether vowel stress is kept, and how a word with several
#     pronunciations or a stimulus without a SUBTLEX entry is counted. Readings: (a) stress stripped
#     (as in the later cohort-model package); (b) stress kept, as both source dictionaries print it.
#     In both, each word counts once in a cohort with its full frequency (standard choice).
#   D4, the amplitude scale of the spectrograms. Readings: (a) as the gammatone filterbank returns
#     them, since this paper states no transform; (b) raised to the power 0.6, as in eLife 2022,
#     whose predictors were "generated as for the single-word data". The edge detector's saturation
#     constant is not given here either; the paper cites Brodbeck et al. (2020) for it.
#
# TRF (Methods, mTRF analysis). Per participant and source dipole, boosting by coordinate descent on the
#   l1 error, 50 ms Hamming basis centred at -100 to 1000 ms (end excluded), y and x centred and
#   divided by the mean absolute value. Five contiguous test partitions; for each, four models, each
#   of the other four partitions serving once as validation data, averaged; training of a predictor
#   stops when it raises the validation error. Step size (delta) 0.005, constant: the default of the
#   code and of Eelbrain 0.34, not stated in the paper. Predictors not filtered (default of the code,
#   filter_x=False). Selective stopping after the first increase (value 1), which the Methods describe.
#   FULL is the model with predictors 1 to 6.
#   D5, the fit metric. "The proportion of the variability in the measured response that was explained"
#     (Figure 2). Readings: (a) on the l1 norm, 1 minus the summed absolute residual over the summed
#     absolute response, which is what Eelbrain's proportion_explained gives for models fitted with
#     the l1 error and what the code calls "det"; (b) on squares, 1 minus residual over total sum of
#     squares.
#
# MAPTEST (Methods, mTRF analysis, paragraph 3). Maps of the metric for two models, on fsaverage,
#   smoothed (Gaussian, SD 5 mm), compared by a mass-univariate related measures t test with TFCE, null
#   from 10,000 random permutations of the model labels, p from the maximum statistic over the
#   analysed area. Significant at p <= 0.05 (Methods, paragraph 4).
#   D6, the tail. The Methods do not say. Readings: (a) one-tailed, full model better, the only form
#     the code gives for testing a term's contribution (OmitComparison, tail 1); (b) two-tailed.
#
# ROI (Results, paragraph 3; Figure 3 legend). The mean over the posterior two thirds of the superior
#   temporal gyrus of the explanatory power of a predictor (metric of FULL minus metric of FULL
#   without it), averaged over the two hemispheres.
#   D7, the label. Readings: (a) the superior temporal gyrus label of the aparc parcellation alone, as this
#     paper words it; (b) that label joined with Heschl's gyrus, as eLife 2022 defines the ROI it
#     calls posterior 2/3. The cut is made along the label's long axis (mne.split_label, which the
#     software wraps; standard choice). Whether maps are smoothed before averaging is not stated; the
#     Methods give smoothing for the map tests only, so unsmoothed is the main result.
#
# RATIO (Results, paragraph 3). ROI entropy value divided by ROI surprisal value, for each participant.
#   Groups compared by a two-sample t test with pooled variance, two-tailed: the printed 28 degrees of
#   freedom are 18 + 12 - 2, and the printed p-values are two-tailed. The participant common to
#   both experiments is counted in each.
#
# TRFROI (Methods, mTRF analysis, paragraphs 4 to 6; Results, last paragraph). The surprisal TRF of FULL,
#   mean of the five test-partition estimates per participant, in a mirror-symmetric region: sources
#   where surprisal significantly improves the fit (p <= 0.05, MAPTEST) in at least one hemisphere,
#   mapped to both. The code maps hemispheres through fsaverage_sym (xhemi).
# PC1 (Methods, mTRF analysis, paragraphs 4 to 6). Per participant and hemisphere, first principal
#   component of the surprisal TRF in TRFROI, sign set so that the average current vector points
#   upward. Time course tested per hemisphere by a mass-univariate one-sample t test against 0 with
#   TFCE, 10,000 random sign permutations, 0 to 1000 ms (Results, last paragraph), two-tailed since the
#   null is "not different from 0".
#   D8, centring before the decomposition. Readings: (a) each source centred over time (standard
#     PCA); (b) not centred.
schema_version: 2
dataset:
  archive: openneuro
  id: ds004276
paper: doi:10.1162/nol_a_00084
claims:
- id: behavior-probe-accuracy-all
  statement: Before the accuracy exclusion, participants answered on average 73.6 of the 97 semantic
    relatedness probes correctly (SD 18.4), and three fell more than one standard deviation below
    the mean.
  source: Materials and Methods, Analysis, Behavioral data
  quote: The mean number of correct probe responses was 73.6 (out of 97) with a standard deviation of
    18.4. The number of correct probe responses was lower than one standard deviation below the mean
    for three participants
  data: with_labels
  expected:
  - quantity: mean number of correct probe responses
    value: 73.6
    tolerance: 7.36
    unit: probes of 97
  - quantity: standard deviation of the number of correct probe responses
    value: 18.4
    tolerance: 1.84
    unit: probes of 97
  criterion: Over the 23 participants left after the a priori exclusion (Methods, Participants), the
    number of probes answered correctly, left hand No and right hand Yes (Methods, Procedure), scored
    against the match column of probes.txt on OSF. One participant answered 13 of 97 correctly and was
    taken to have swapped hands. The paper does not say how that participant enters the mean and SD.
    Readings are (a) with 13 correct; (b) with the answers reversed, 84 correct. Whether the SD divides
    by n or n - 1 is not stated; n - 1 is used as the standard choice. Reproduced when both values are
    within tolerance and three participants besides the one with swapped hands fall below the mean
    minus one SD, under one reading. Partially reproduced when the values match and the count does not.
- id: behavior-probe-accuracy-included
  statement: The participants included in the analyses answered at least 69% of the relatedness probes
    correctly, with a group mean of 82.9%.
  source: Results, paragraph 1
  quote: Subjects included in the analyses presented here responded accurately to at least 69% of
    relatedness probes (group mean 82.9%).
  data: with_labels
  expected:
  - quantity: lowest accuracy among included participants
    value: 69
    tolerance: 6.9
    unit: percent
  - quantity: group mean accuracy of included participants
    value: 82.9
    tolerance: 8.29
    unit: percent
  criterion: Accuracy over the 97 probes, scored as in behavior-probe-accuracy-all, for the 18 included
    participants (D2). The participant with 13 correct answers was kept, so the stated minimum of 69%
    can only hold with that participant's answers reversed or left out. Readings are (a) reversed;
    (b) left out of the minimum and mean. Reproduced when both values are within tolerance under
    one reading.
- id: methods-full-model-performance
  statement: At the best current dipole, the full model explained 2.9% of the variability of the
    source-localized responses in held-out data, and the correlation of predicted with measured
    responses reached 0.25.
  source: Materials and Methods, Overall model performance
  quote: The full model explained 2.9% of the variability of the source-localized MEG responses at the
    best current dipole. A more common metric is the correlation between the predicted and the actual
    MEG signal, which reached r = 0.25
  data: with_inputs
  expected:
  - quantity: proportion of variability explained at the best dipole
    value: 2.9
    tolerance: 0.29
    unit: percent
  - quantity: correlation of predicted and measured response at the best dipole
    value: 0.25
    tolerance: 0.025
  criterion: PREP, PRED and TRF, model FULL. Each metric is averaged across the 18 participants at each
    source, then the maximum over sources is taken (same section). The explained variability is given
    under both readings of D5. Maps are not smoothed, as smoothing is described for the model
    comparisons only. Reproduced when both values are within tolerance, the first under one reading.
    Partially reproduced when one is.
- id: methods-first-phoneme-not-separate
  statement: Modelling surprisal and entropy at the first phoneme separately from later phonemes does
    not significantly improve the model.
  source: Materials and Methods, Status of the first phoneme
  quote: The more complex model, in which they were modeled separately, was not significantly better (
    p = 0.341, multiple comparison correction in bilateral temporal lobe only).
  statistics:
  - test: mass-univariate related measures t test with TFCE
    p: 0.341
    corrected: TFCE, bilateral temporal lobe
    n: 18 participants
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test. PREP, PRED and TRF for FULL and for a model
    where surprisal and entropy are each split into a word-initial and a non-initial predictor. MAPTEST
    of the split model against FULL with correction over the bilateral temporal lobe only (same
    section). The question asked is whether the split model is better, so the test is one-tailed, with
    the two-tailed p shown. Reproduced when p > 0.05, not reproduced otherwise. The largest t and the
    mean difference are reported. The temporal lobe labels are not listed here; eLife 2022 uses the
    superior, middle and inferior temporal gyri, Heschl's gyrus and the superior temporal sulcus.
- id: fig3a-surprisal-improves-model
  statement: In single words, phoneme surprisal explains part of the brain response that acoustic
    predictors, word and phoneme onsets and cohort entropy do not.
  source: Results, paragraph 2; Figure 3A
  quote: We found that the full model was significantly better than the model without phoneme surprisal
    ( p < 0.001), indicating that phoneme surprisal explains a component of the brain responses that
    none of the other included variables could explain.
  statistics:
  - test: mass-univariate related measures t test with TFCE
    p: 0.001
    p_relation: "<"
    corrected: TFCE
    n: 18 participants
  data: with_inputs
  criterion: PREP, PRED and TRF for FULL and for FULL without surprisal, compared by MAPTEST over the
    temporal, frontal and parietal lobes. Reproduced when FULL is better at p < 0.05 corrected, under
    the readings of D5 and D6. The p-value is reported against the printed bound of 0.001. The readings
    of D3 and D4 are run as well. If the readings give different outcomes, the author's rule for an
    open detail applies.
- id: fig3a-surprisal-in-stg
  statement: The effect of phoneme surprisal in single words lies along the superior temporal gyrus.
  source: Discussion, paragraph 1; Figure 3A
  quote: The spatial distribution of the effect along the superior temporal gyrus is also consistent with
    previous work.
  data: with_inputs
  depends_on:
  - fig3a-surprisal-improves-model
  criterion: The paper shows this as a map (Figure 3A, p < 0.05 corrected) and gives no measure. The map
    of fig3a-surprisal-improves-model is used. The sentence allows two readings, (a) the significant
    region includes sources in the superior temporal gyrus (aparc label); (b) the peak t value of the
    map lies in that label or in Heschl's gyrus, which it borders. Reproduced when both hold, partially
    reproduced when one does. The paper does not say in which hemispheres; each is reported.
- id: fig3a-entropy-no-improvement
  statement: In single words, cohort entropy does not significantly improve the model.
  source: Results, paragraph 2; Figure 3A and 3B
  quote: However, comparison with the model lacking cohort entropy led to no significant difference ( p =
    0.260, see Figure 3A and B ).
  statistics:
  - test: mass-univariate related measures t test with TFCE
    p: 0.26
    corrected: TFCE
    n: 18 participants
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test. PREP, PRED and TRF for FULL and for FULL
    without entropy, compared by MAPTEST over the temporal, frontal and parietal lobes. Reproduced when
    p > 0.05, not reproduced when FULL is better at p <= 0.05. The tail is open (D6); the one-tailed
    test, which is the more likely to find an effect and is the code's form, decides, and the two-tailed
    p is shown. The largest t and the ROI effect size are reported. Metric D5 (a) decides, as the
    named software computes it, with (b) shown.
- id: fig3-surprisal-greater-than-entropy
  statement: In single words, the explanatory power of phoneme surprisal is significantly larger than
    that of cohort entropy.
  source: Results, paragraph 2
  quote: "The model improvement due to surprisal (i.e., the explanatory power of surprisal) was
    significantly larger than that due to entropy ( p = 0.007)."
  statistics:
  - test: mass-univariate related measures t test with TFCE
    p: 0.007
    corrected: TFCE
    n: 18 participants
  data: with_inputs
  depends_on:
  - fig3a-surprisal-improves-model
  - fig3a-entropy-no-improvement
  criterion: MAPTEST on the explanatory power maps of surprisal and entropy, which is the same as testing
    FULL without entropy against FULL without surprisal. Reproduced when surprisal exceeds entropy at
    p < 0.05 corrected. The tail is open (D6), as (a) one-tailed, surprisal larger; (b) two-tailed.
    Metric as in D5.
- id: results-exclusions-do-not-matter
  statement: The statistical outcomes are the same when participants are not excluded for low probe
    accuracy.
  source: Results, paragraph 1
  quote: note that statistical outcomes do not change when behavioral exclusions are not applied
  data: with_inputs
  depends_on:
  - fig3a-surprisal-improves-model
  - fig3a-entropy-no-improvement
  - fig3-surprisal-greater-than-entropy
  criterion: The three tests of Results, paragraph 2 are repeated with the three participants excluded for
    accuracy put back, 21 in all (24 less one for fatigue and two for noise; Methods, Participants).
    Reproduced when surprisal is significant, entropy is not, and surprisal exceeds entropy, each at
    0.05 as in the claims this one depends on. Partially reproduced when two of the three hold. The
    paper does not list which outcomes it checked. Readings are (a) these three; (b) these and the
    comparison of ratios in fig3bc-ratio-higher-continuous.
- id: results-predictor-correlation-single-words
  statement: Over all phonemes of the single-word stimuli, phoneme surprisal and cohort entropy correlate
    at r = 0.39.
  source: Results, paragraph 3
  quote: "The correlation between the surprisal and entropy values over all phonemes was similar in the two
    data sets (single words: r = 0.39"
  data: with_inputs
  expected:
    quantity: correlation of surprisal and entropy over phonemes, single words
    value: 0.39
    tolerance: 0.039
  criterion: Surprisal and entropy computed as in PRED for the 4,889 phonemes of the 1,000 words, with
    both readings of D3. The correlation is taken to be Pearson's, as the paper writes r and names no
    other. Reproduced when the value is within tolerance under one reading. This needs the stimulus
    list, SUBTLEX and the CMU dictionary, and no MEG data.
- id: results-predictor-correlation-continuous
  statement: Over all phonemes of the audiobook, phoneme surprisal and cohort entropy correlate at r =
    0.41, similar to the single-word stimuli.
  source: Results, paragraph 3
  quote: "The correlation between the surprisal and entropy values over all phonemes was similar in the two
    data sets (single words: r = 0.39; continuous speech: r = 0.41)."
  data: elsewhere
  where: Dryad doi:10.5061/dryad.nvx0k6dv0
  expected:
    quantity: correlation of surprisal and entropy over phonemes, continuous speech
    value: 0.41
    tolerance: 0.041
  criterion: As results-predictor-correlation-single-words, for the 27,810 phonemes of the audiobook, with
    predictors generated as for the single-word data (Methods, Comparison with connected speech). Word
    frequencies are therefore from SUBTLEX. The predictors published with eLife 2022 take their
    word prior from another corpus (COCA) and are a variant.
- id: fig3b-effect-size-surprisal-single
  statement: In the superior temporal region of interest, the predictive power of phoneme surprisal in
    single words has a large effect size (d = 1.62).
  source: Results, paragraph 4; Figure 3B
  quote: "effect sizes for predictive power in the ROI were large for surprisal in both paradigms (single
    words: d = 1.62"
  data: with_inputs
  expected:
    quantity: Cohen's d of surprisal predictive power in the ROI, single words
    value: 1.62
    tolerance: 0.162
  criterion: ROI value of surprisal for each of the 18 participants. The formula for d is not given. It is
    taken as the mean over the standard deviation (n - 1) of the participants' values, the one-sample
    form for a difference between two models, as a standard choice. Readings D5 and D7. Reproduced when
    d is within tolerance under one reading. Partially reproduced when d is outside tolerance and at
    least 0.8, the usual bound for "large", which the paper does not define.
- id: fig3b-effect-size-entropy-single
  statement: In the same region, the effect size of cohort entropy in single words is not large (d =
    0.39).
  source: Results, paragraph 4; Figure 3B
  quote: "but for entropy only in connected speech ( d = 1.72) and not in single words ( d = 0.39)."
  data: with_inputs
  expected:
    quantity: Cohen's d of entropy predictive power in the ROI, single words
    value: 0.39
    tolerance: 0.039
  criterion: As fig3b-effect-size-surprisal-single, for entropy. Reproduced when d is within tolerance
    under one reading of D5 and D7. Partially reproduced when it is outside tolerance and below 0.8,
    the usual bound for "large", which the paper does not define.
- id: fig3-roi-hemispheres-single
  statement: In single words, the predictive power in the region of interest does not differ between the
    left and right hemispheres, for surprisal or for entropy.
  source: Results, paragraph 4
  quote: This value did not differ between the left and right hemisphere ROIs in any of the four categories
    (surprisal/entropy, single words/continuous speech; all t ≤ 1.74, p ≥ 0.110)
  statistics:
  - about: smallest p of four comparisons, two of them in single words
    test: t test between hemispheres
    p: 0.11
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test, a t test at 0.05 between the left and the
    right ROI value. It is taken as paired and two-tailed, since both values come from each
    participant. The printed pair t = 1.74, p = 0.110 fits 11 degrees of freedom two-tailed, that is 12
    paired values. ROI as in Results, paragraph 4, before averaging hemispheres. Reproduced when neither
    surprisal nor entropy differs (p > 0.05), not reproduced when either does. Label D7 (a), which is
    the paper's wording, and metric D5 (a) decide, with the others shown.
- id: fig3-roi-hemispheres-continuous
  statement: In continuous speech, the predictive power in the region of interest does not differ between
    the left and right hemispheres, for surprisal or for entropy.
  source: Results, paragraph 4
  quote: This value did not differ between the left and right hemisphere ROIs in any of the four categories
    (surprisal/entropy, single words/continuous speech; all t ≤ 1.74, p ≥ 0.110)
  statistics:
  - about: smallest p of four comparisons, two of them in continuous speech
    test: t test between hemispheres
    p: 0.11
  data: elsewhere
  where: Dryad doi:10.5061/dryad.nvx0k6dv0
  criterion: As fig3-roi-hemispheres-single, on the 12 participants of the continuous-speech data with four
    partitions in TRF.
- id: fig3d-continuous-surprisal
  statement: In continuous speech, phoneme surprisal significantly improves the model.
  source: Results, paragraph 3; Figure 3C and 3D
  quote: for the continuous-speech data (see Figure 3C and D ), phoneme surprisal significantly improved the
    model ( p < 0.001)
  statistics:
  - test: mass-univariate related measures t test with TFCE
    p: 0.001
    p_relation: "<"
    corrected: TFCE
    n: 12 participants
  data: elsewhere
  where: Dryad doi:10.5061/dryad.nvx0k6dv0
  criterion: As fig3a-surprisal-improves-model, on all 47 min from the 12 participants, with four partitions
    in place of five (Methods, Comparison with connected speech). Reproduced when FULL is better than
    FULL without surprisal at p < 0.05 corrected.
- id: fig3d-continuous-entropy
  statement: In continuous speech, cohort entropy significantly improves the model, unlike in single words.
  source: Results, paragraph 3; Figure 3C and 3D
  quote: phoneme surprisal significantly improved the model ( p < 0.001) and cohort entropy did as well ( p <
    0.001).
  statistics:
  - test: mass-univariate related measures t test with TFCE
    p: 0.001
    p_relation: "<"
    corrected: TFCE
    n: 12 participants
  data: elsewhere
  where: Dryad doi:10.5061/dryad.nvx0k6dv0
  criterion: As fig3d-continuous-surprisal, for FULL against FULL without entropy. Reproduced when FULL is
    better at p < 0.05 corrected.
- id: fig3-continuous-surprisal-entropy-equal
  statement: In continuous speech, the explanatory power of phoneme surprisal and that of cohort entropy do
    not differ significantly.
  source: Results, paragraph 3
  quote: In the whole brain analysis, the explanatory power of phoneme surprisal and cohort entropy did not
    differ significantly ( p = 0.720).
  statistics:
  - test: mass-univariate related measures t test with TFCE
    p: 0.72
    corrected: TFCE
    n: 12 participants
  data: elsewhere
  where: Dryad doi:10.5061/dryad.nvx0k6dv0
  depends_on:
  - fig3d-continuous-surprisal
  - fig3d-continuous-entropy
  criterion: A claim of absence, judged on the paper's test, MAPTEST between the two explanatory power maps
    as in fig3-surprisal-greater-than-entropy, on the continuous-speech data with four partitions. The
    statement is of no difference in either direction, so the test is two-tailed, with the one-tailed p
    shown. Reproduced when p > 0.05. "Whole brain" is taken as the same temporal, frontal and parietal
    area, which the Introduction says holds unless noted.
- id: fig3c-effect-sizes-continuous
  statement: In continuous speech, the effect sizes in the region of interest are large for both phoneme
    surprisal (d = 2.14) and cohort entropy (d = 1.72).
  source: Results, paragraph 4; Figure 3C
  quote: "effect sizes for predictive power in the ROI were large for surprisal in both paradigms (single
    words: d = 1.62; connected speech: d = 2.14) but for entropy only in connected speech ( d = 1.72)"
  data: elsewhere
  where: Dryad doi:10.5061/dryad.nvx0k6dv0
  expected:
  - quantity: Cohen's d of surprisal predictive power in the ROI, continuous speech
    value: 2.14
    tolerance: 0.214
  - quantity: Cohen's d of entropy predictive power in the ROI, continuous speech
    value: 1.72
    tolerance: 0.172
  criterion: As fig3b-effect-size-surprisal-single, on the 12 participants of the continuous-speech data with
    four partitions. Reproduced when both are within tolerance under one combination of readings.
    Partially reproduced when both are at least 0.8 and not both within tolerance.
- id: fig3b-ratio-single-words
  statement: In single words, the ratio of the predictive power of entropy to that of surprisal is close to
    zero on average (mean 0.10, SD 0.59).
  source: Results, paragraph 4
  quote: "single words M = 0.10, SD = 0.59"
  data: with_inputs
  expected:
  - quantity: mean entropy to surprisal ratio, single words
    value: 0.10
    tolerance: 0.14
  - quantity: SD of the entropy to surprisal ratio, single words
    value: 0.59
    tolerance: 0.059
  criterion: RATIO for the 18 participants, with readings D5 and D7. The tolerance on the mean is one standard
    error from the paper's own spread, 0.59 / sqrt(18) = 0.14, since 10% of a mean near zero would be
    0.01. The SD has the usual 10%. Reproduced when both are within tolerance under one reading,
    partially reproduced when only the mean is. A participant whose surprisal value is near zero can
    dominate the ratio; the paper names no rule for this, so none is applied and the values are shown.
- id: fig3bc-ratio-higher-continuous
  statement: The ratio of the predictive power of entropy to that of surprisal is significantly higher for
    continuous speech than for single words, so the two measures contribute in different proportions in
    the two experiments.
  source: Results, paragraph 4; Figure 3B and 3C
  quote: "This ratio was significantly higher for continuous speech than for single words (continuous speech M
    = 0.68, SD = 0.45; single words M = 0.10, SD = 0.59; t 28 = 2.80, p = 0.009)."
  statistics:
  - test: t test between experiments
    statistic: t(28) = 2.80
    p: 0.009
    n: 18 single-word and 12 continuous-speech participants
  data: with_inputs
  depends_on:
  - fig3b-ratio-single-words
  expected:
  - quantity: mean entropy to surprisal ratio, continuous speech
    value: 0.68
    tolerance: 0.13
  criterion: RATIO in both experiments, with the continuous-speech data from Dryad
    doi:10.5061/dryad.nvx0k6dv0 as the outside input, analysed with four partitions (Methods, Comparison
    with connected speech). Reproduced when the ratio is higher for continuous speech at p < 0.05 and
    the continuous mean is within tolerance, one standard error from the paper's spread, 0.45 / sqrt(12)
    = 0.13. Partially reproduced when the test holds and the mean is outside. Readings D5 and D7.
- id: fig4-effect-sizes-matched
  statement: With the continuous-speech data cut to the number of phonemes of the single-word experiment, the
    effect sizes shrink but stay large (surprisal d = 1.45, entropy d = 1.36).
  source: Results, paragraph 5; Figure 4
  quote: "this reduction in the amount of data led to a reduction in effect sizes for continuous speech
    (surprisal: d = 1.45; entropy: d = 1.36)"
  data: elsewhere
  where: Dryad doi:10.5061/dryad.nvx0k6dv0
  depends_on:
  - fig3c-effect-sizes-continuous
  expected:
  - quantity: Cohen's d of surprisal predictive power in the ROI, segments 5 and 6
    value: 1.45
    tolerance: 0.145
  - quantity: Cohen's d of entropy predictive power in the ROI, segments 5 and 6
    value: 1.36
    tolerance: 0.136
  criterion: As fig3c-effect-sizes-continuous, using only audiobook segments 5 and 6 (4,964 phonemes) and five
    partitions (Methods, Comparison with connected speech). Reproduced when both are within tolerance
    under one combination of readings D5 and D7. Partially reproduced when both are lower than with
    the full data and not both within tolerance.
- id: fig4-ratio-higher-matched
  statement: With the number of phonemes matched, the ratio of the predictive power of entropy to that of
    surprisal is still higher in continuous speech than in single words.
  source: Results, paragraph 5; Figure 4
  quote: "The ratio between entropy and surprisal was still higher in the continuous-speech data than in single
    words (continuous speech: M = 1.01, SD = 0.73; vs. single words: t 28 = 3.67, p = 0.001)."
  statistics:
  - test: t test between experiments
    statistic: t(28) = 3.67
    p: 0.001
    n: 18 single-word and 12 continuous-speech participants
  data: with_inputs
  depends_on:
  - fig3b-ratio-single-words
  expected:
  - quantity: mean entropy to surprisal ratio, continuous speech, segments 5 and 6
    value: 1.01
    tolerance: 0.21
  criterion: As fig3bc-ratio-higher-continuous, using only audiobook segments 5 and 6 and five partitions
    (Methods, Comparison with connected speech; Dryad doi:10.5061/dryad.nvx0k6dv0). Reproduced when the
    ratio is higher for continuous speech at p < 0.05 and the mean is within one standard error from
    the paper's spread, 0.73 / sqrt(12) = 0.21. Partially reproduced when the test holds and the mean
    is outside.
- id: results-syllables-surprisal-greater
  statement: When mono- and multisyllabic words have separate predictors, surprisal has higher predictive
    power than entropy in the region of interest for both kinds of word.
  source: Results, paragraph 6
  quote: "the overall pattern remained the same, with higher predictive power for surprisal than entropy
    (average in the ROI, monosyllabic: t 28 = 2.42, p = 0.027; multisyllabic: t 28 = 5.06, p < 0.001)."
  statistics:
  - about: surprisal against entropy, monosyllabic words
    test: t test
    statistic: t(28) = 2.42
    p: 0.027
  - about: surprisal against entropy, multisyllabic words
    test: t test
    statistic: t(28) = 5.06
    p: 0.001
    p_relation: "<"
  data: with_inputs
  criterion: TRF with surprisal and entropy each split into a monosyllabic and a multisyllabic predictor (Results,
    paragraph 6). The explanatory power of each of the four is the metric of this model minus that of
    the model without it, averaged as in ROI. Surprisal is compared with entropy within each word type by
    a paired two-tailed t test over the 18 participants. The printed 28 degrees of freedom do not fit a
    comparison within 18 people. The printed p = 0.027 for t = 2.42 fits 17 degrees of freedom,
    two-tailed, and not 28, so the paired test is what the numbers support. Reproduced when surprisal is higher at p <
    0.05 for both word types, partially reproduced when it is for one. The paper counts 453 mono- and 547
    multisyllabic words, while the stimulus table on OSF has 436 with NumSylls = 1. The definition used
    is therefore open. Readings are (a) NumSylls in that table; (b) one vowel in the pronunciation the
    CMU dictionary gives. The word and phoneme onset predictors are not said to be split and are not.
    Readings D5 and D7.
- id: fig5a-two-peaks
  statement: The response to phoneme surprisal in single words has two broad peaks, at about 100 and 350 ms.
  source: Results, last paragraph; Figure 5A
  quote: The overall TRF amplitude exhibited two broad peaks, centered on approximately 100 and 350 ms latency
    ( Figure 5A ).
  data: with_inputs
  depends_on:
  - fig3a-surprisal-improves-model
  expected:
  - quantity: latency of the early peak
    value: 100
    tolerance: 25
    unit: ms
  - quantity: latency of the late peak
    value: 350
    tolerance: 35
    unit: ms
  criterion: TRFROI. The absolute TRF values are averaged over the region (Methods, mTRF analysis; the legend
    says summed, which changes only the scale) and over participants, for each hemisphere. The
    peaks are the largest local maxima below and above the trough between them, in 0 to 1000 ms.
    How the paper read the centres is not stated. Readings are (a) the maximum of each peak; (b) the
    midpoint of each peak at half its height above the trough. The early tolerance is half the 50 ms
    basis window, since the latency is given as approximate and 10% would be a single sample. The late
    one is 10%. Reproduced when both peaks are within tolerance in the average of the two hemispheres
    under one reading, partially reproduced when one is.
- id: fig5b-peaks-in-stg
  statement: At both peaks, the estimated currents are consistent with primary sources in the superior temporal
    gyrus of both hemispheres.
  source: Results, last paragraph; Figure 5B
  quote: The anatomical distribution of estimated currents in both peaks is consistent with primary sources in the
    bilateral superior temporal gyrus ( Figure 5B ).
  data: with_inputs
  depends_on:
  - fig5a-two-peaks
  criterion: The absolute surprisal TRF averaged over a time window and participants, smoothed (Gaussian, SD 5 mm),
    over the whole analysed area and not only the region of interest (Methods, mTRF analysis; Figure
    5B legend). The windows are drawn as bars in Figure 5A and not given in numbers. Readings are (a)
    each peak's latency plus and minus 50 ms; (b) each peak's width at half its height above the trough.
    The paper judges the maps by eye. The measure here is the place of the largest value in each hemisphere.
    Reproduced when, for both peaks and both hemispheres, it lies in the superior temporal gyrus or Heschl's
    gyrus (aparc). Partially reproduced when that holds for at least two of the four. The outcome
    rests on this measure as an assumption, and the maps are shown.
- id: fig5c-current-directions
  statement: The early peak of the surprisal response has an upward current direction and the second peak a downward
    one.
  source: Results, last paragraph; Figure 5C
  quote: The corresponding time course, visualized in Figure 5C , indicates that the early peak had an upward
    current direction, while the second peak was dominated by downward current.
  data: with_inputs
  depends_on:
  - fig5a-two-peaks
  criterion: PC1, with both readings of D8. The time course averaged over participants is positive at the early
    peak and negative at the late peak, at the latencies of fig5a-two-peaks. Reproduced when this holds
    in both hemispheres, partially reproduced when it holds in one. The significant times of the paper's
    one-sample test are reported with it. "Upward" is taken as the positive superior axis of the average
    current vector over the region (Methods, mTRF analysis).
- id: fig5c-early-peak-not-significant-right
  statement: The early peak of the time course does not reach significance in the right hemisphere.
  source: Results, last paragraph; Figure 5C
  quote: Even though activity in the early peak did not reach significance in the right hemisphere
  data: with_inputs
  depends_on:
  - fig5c-current-directions
  criterion: A claim of absence, judged on the paper's test, the one-sample test of PC1 in the right hemisphere,
    corrected over 0 to 1000 ms at p <= 0.05. Reproduced when no time point of the early peak
    (from 0 ms to the change of sign or trough after it) is significant. The sentence implies that
    the left hemisphere is significant there, and that is reported. D8 (a) decides, with (b) shown.
- id: fig5c-no-hemisphere-difference
  statement: The time course of the surprisal response does not differ significantly between the hemispheres.
  source: Results, last paragraph
  quote: the difference between hemispheres was not significant ( p = 0.063, at 70 ms)
  statistics:
  - about: smallest p over time, at 70 ms
    test: mass-univariate repeated measures t test with TFCE
    p: 0.063
    corrected: TFCE, 0 to 1000 ms
    n: 18 participants
  data: with_inputs
  depends_on:
  - fig5c-current-directions
  criterion: A claim of absence, judged on the paper's test, a mass-univariate repeated measures t test between
    the left and right time courses of PC1 with the parameters of the one-sample test (Methods, mTRF
    analysis, last paragraph), two-tailed. Reproduced when no time point in 0 to 1000 ms has p <= 0.05. The
    smallest p and its latency are reported against 0.063 at 70 ms. D8 (a) decides, with (b) shown.
EOF
python tools/claims_check.py claims/gaston-2023.yaml paper/10.1162-nol_a_00084.txt
grep -nE "—|\brather\b" claims/gaston-2023.yaml; awk 'length>112' claims/gaston-2023.yaml; git status --short
python3 - <<'E'
from math import gamma,sqrt,pi
def p(t,v,n=200000,T=200):
  c=gamma((v+1)/2)/sqrt(v*pi)/gamma(v/2);h=(T-t)/n
  return 2*sum(c*(1+(t+(i+.5)*h)**2/v)**(-(v+1)/2) for i in range(n))*h
for t,v in((2.42,17),(2.42,28),(1.74,11),(1.74,17),(2.80,28),(3.67,28)):print(t,v,round(p(t,v),4))
import yaml,re
d=yaml.safe_load(open('claims/gaston-2023.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])
from collections import Counter;print(Counter(c.get('data') for c in d))
ids={c['id'] for c in d};print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
sed -n 285,312p paper/10.1162-nol_a_00084.txt | cut -c1-60; sed -n 313,336p paper/10.1162-nol_a_00084.txt | cut -c1-70
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/(b) stress kept, as both source dictionaries print it\./(b) stress kept, as CMU and the MALD table print it./' claims/gaston-2023.yaml
grep -n "_variability\|residual :" -A5 $TMPDIR/eel/eelbrain/_trf/_boosting.py | head -50
python tools/claims_check.py claims/gaston-2023.yaml paper/10.1162-nol_a_00084.txt; grep -n "stress kept" claims/gaston-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/gaston-2023.yaml`: 29 claims, and the checker reports 0 problems. Nothing was committed.

**Text read**
- I read the published article from PubMed Central (PMC10205071): main text, Methods and legends. It cites no supplement.
- There was no PDF and no figure images, so nothing is read off a figure.

**Code read**
- The OSF page (u56ea) holds the stimulus table, the probe list and the Presentation scripts. Its wiki links to the TRF-Tools repository, read at commit 238081a.
- TRF-Tools is a general toolbox with **no script for this study**: no parameters, participant list, ICA selection or cohort calculation.
- I also read Eelbrain v0.34, which the Methods name, and the Methods of Brodbeck et al. 2022b, which the paper refers to. I did not look at the dataset's files.

**Claims**

| | Count |
|---|---|
| Claims, each with a quote and a criterion | 29 |
| With statistics | 13 |
| With expected values | 13 |
| `with_inputs` (MALD, SUBTLEX, CMU; two also need the Dryad data) | 20 |
| `with_labels` (probe accuracy) | 2 |
| `elsewhere` (audiobook data, Dryad doi:10.5061/dryad.nvx0k6dv0) | 7 |

**Details left open, with the readings named**
- **ICA components:** chosen by hand and not listed, so they cannot be recovered. A documented selection is an assumption, with no ICA as a variant.
- **The 18 participants:** not identified. Use the archive's list, or the accuracy rule.
- **Lexicon:** vowel stress stripped or kept.
- **Spectrogram scale:** as the filterbank returns it, or to the power 0.6.
- **Fit metric:** proportion explained on the l1 norm, or on squares.
- **Tail of the map tests:** one-tailed (the code's form) or two-tailed.
- **Region of interest:** superior temporal gyrus alone, or joined with Heschl's gyrus.
- **PCA:** centred over time or not.
- **Participant with swapped hands:** scored as 13 or 84 correct in the overall mean. For the included group, reversed or left out.
- **Smaller points, in their own criteria:** the formula for d, how peak centres and map windows were set, and which outcomes were rechecked without exclusions.

**Problems in the paper**
- The syllable tests print t(28), but p = 0.027 for t = 2.42 fits 17 degrees of freedom, a paired test over 18 people.
- The paper counts 453 monosyllabic words; its own stimulus table gives 436. Two definitions are named.
- A minimum accuracy of 69% cannot hold for the participant with 13 of 97 correct unless their answers are reversed or left out.

**Tolerances other than 10%**
- The three mean ratios use one standard error from the paper's own spread.
- The early peak uses 25 ms, half the basis window.

## End of run

25 turns, 5 minutes, $1.95 at API prices, result: success.
