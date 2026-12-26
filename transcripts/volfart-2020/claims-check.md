# volfart-2020 · claims-check · run 51891686761

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; for f in paper/*.txt; do echo "== $f"; python tools/claims_check.py claims/volfart-2020.yaml $f; done; grep -n -i "reader" docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/volfart-2020.yaml"
}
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

```
1	# Claims for Volfart et al. (2020), PLoS Biology,
2	# "Neurophysiological evidence for crossmodal (face-name) person-identity representation in the
3	# human left ventral temporal cortex", doi:10.1371/journal.pbio.3000659.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, JATS XML from PubMed Central (PMC7159237), flattened: main text,
8	# Materials and methods, and the legends of the supplement (S1 to S9 Fig; the article has no other
9	# supplement). No PDF was supplied and no figure image was opened; no number below is read from a
10	# figure.
11	#
12	# Code read. The paper links no analysis script of its own. It links the toolbox it used, Letswave 5
13	# (github.com/NOCIONS/Letswave5, commit d56679cf) and its successor Letswave 6
14	# (github.com/NOCIONS/letswave6, commit 7932ccfd). Read there: LW_SNR.m, LW_FFT.m, LW_chunkepochs.m
15	# and RLW_SNR.m. They settle three points the Methods leave open. The Z-score divides by the sample
16	# standard deviation (Matlab std, n - 1). The extremes left out of a baseline are one maximum and
17	# one minimum taken after the bins of both sides are pooled (when the number of extremes is 1). The
18	# amplitude spectrum is abs(fft)/N, doubled when half the spectrum is kept. The bin settings the
19	# authors typed into the toolbox are not recorded in it.
20	#
[... 1033 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p paper/*.txt | cut -c1-12000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 141,300p paper/*.txt | cut -c1-12000; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 301,434p paper/*.txt | cut -c1-600 | head -c 9000; tail -40 claims/bech-2026.yaml; grep -l "^checks" claims/*.yaml | wc -l; grep -n -i "checks" tools/claims_check.py tools/*.py | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000659.txt",
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000659.txt",
 "offset": 121,
 "limit": 135
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000659.txt",
 "offset": 256
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p lw && cd lw && for r in "Letswave5 d56679cf" "letswave6 7932ccfd"; do set -- $r; git clone -q --filter=blob:none https://github.com/NOCIONS/$1 $1 2>&1 | tail -2; git -C $1 log -1 --format=%H; git -C $1 checkout -q $2 2>&1 | tail -1; find $1 \( -iname "*LW_SNR.m" -o -iname "LW_FFT.m" -o -iname "LW_chunkepochs.m" \); done; f=$(find . -name LW_SNR.m | head -1); cat "$f"; f=$(find . -name LW_FFT.m | head -1); cat "$f" | head -120
```

**Agent calls Bash**

```bash
python - <<'E'
from scipy.stats import f,t
print(f.sf(5.996,2,38),f.sf(1.026,1,19),f.sf(3.533,2,38),f.sf(8.498,1,19),f.sf(5.003,1,19),f.sf(1.247,1,19),f.sf(.883,2,38),2*t.sf(1.208,19),2*t.sf(2.726,19),2*t.sf(1.509,19),f.sf(4.92,2,22))
E
sed -n 1,400p schemas/claims.schema.json | grep -n -A25 '"checks"\|"expected"' | head -90
```

```
d56679cf23c9eaca6e33044f8b7d9afb75ffb3c8
Letswave5/GLW/GLW_SNR.m
Letswave5/LW/LW_SNR.m
Letswave5/LW/LW_FFT.m
Letswave5/LW/LW_chunkepochs.m
7932ccfd570dc55ba1c5ae8e062147afce615496
letswave6/RLW/RLW_SNR.m
letswave6/GLW/GLW_SNR.m
letswave6/LW/LW_SNR.m
letswave6/LW/LW_FFT.m
function [outheader,outdata] = LW_SNR(header,data,dx1,dx2,operation,nextremes)
% LW_SNR
%
% Inputs
% - header (LW5 header)
% - data (LW5 data)
% - dx1 : begin of sliding baseline interval (bin)
% - dx2 : end of sliding baseline interval (bin)
% - operation : 'subtract','snr','percent'
%
[... 220 more lines not kept]
```

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'scipy'
103:          "expected": {
104-            "description": "The reported numbers the claim rests on, each with a tolerance: one, or a list.",
105-            "oneOf": [
106-              {
107-                "$ref": "#/$defs/expected"
108-              },
109-              {
110-                "type": "array",
111-                "minItems": 1,
112-                "items": {
113-                  "$ref": "#/$defs/expected"
114-                }
115-              }
116-            ]
117-          },
118-          "statistics": {
119-            "description": "The statistical support the paper reports for the finding: one entry per test or interval, as the paper gives it. A record of the paper, not a target with a tolerance (that is `expected`).",
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lw && tail -n +112 Letswave5/LW/LW_FFT.m; grep -rn -i "half" --include=*.m Letswave5/GLW/GLW_FFT.m letswave6/LW/LW_FFT.m letswave6/RLW/RLW_FFT.m | head -30; cat Letswave5/LW/LW_chunkepochs.m | head -90; grep -n "std(\|sort(\|num_extreme\|xstart\|mean(" letswave6/RLW/RLW_SNR.m
```

```
end;
            end;
        end;
    end;
end;


% Do we need to normalize?
if strcmpi(normalize,'yes');
data=data/size(data,6);
end

%Do we need to square? (power)
if strcmpi(output,'power');
    data=data.^2;
end;

%half if half=1
if half==1;
    outdata(:,:,:,:,:,:)=data(:,:,:,:,:,1:fix(size(data,6)/2));
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,60p $TMPDIR/lw/Letswave5/GLW/GLW_FFT.m; grep -n -i "halfcheck\|normalize\|'Value'" $TMPDIR/lw/Letswave5/GLW/GLW_FFT.m; ls -a | head -40; git status --short | head
```

```
if nargout
    [varargout{1:nargout}] = gui_mainfcn(gui_State, varargin{:});
else
    gui_mainfcn(gui_State, varargin{:});
end
% End initialization code - DO NOT EDIT





% --- Executes just before GLW_FFT is made visible.
function GLW_FFT_OpeningFcn(hObject, eventdata, handles, varargin)
% This function has no output args, see OutputFcn.
% hObject    handle to figure
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)
% varargin   command line arguments to GLW_FFT (see VARARGIN)
% Choose default command line output for GLW_FFT
handles.output = hObject;
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lw && sed -n 1,35p letswave6/RLW/RLW_FFT.m; sed -n 100,170p letswave6/RLW/RLW_FFT.m; sed -n 60,70p letswave6/LW/LW_FFT.m; f=Letswave5/GLW/GLW_FFT.fig; ls -la $f; pip list 2>/dev/null | grep -i -E "yaml|scipy"
```

```
function [out_header,out_data,message_string,time_header]=RLW_FFT(header,data,varargin);
%RLW_FFT
%
%FFT
%
%varargin
%'output' ('amplitude') %'power','amplitude','complex','phase','real','imag','special'
%'half_spectrum' (1)
%'normalize' (1 or 2 - divide by N or N/2)
%
% Author : 
% Andre Mouraux
% Institute of Neurosciences (IONS)
% Universite catholique de louvain (UCL)
% Belgium
% 
% Contact : [removed: an e-mail address]
% This function is part of Letswave 6
% See http://nocions.webnode.com/letswave for additional information
%
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
p='claims/volfart-2020.yaml'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a)
    s=s.replace(a,b)
r('''# and RLW_SNR.m. They settle three points the Methods leave open. The Z-score divides by the sample
# standard deviation (Matlab std, n - 1). The extremes left out of a baseline are one maximum and
# one minimum taken after the bins of both sides are pooled (when the number of extremes is 1). The
# amplitude spectrum is abs(fft)/N, doubled when half the spectrum is kept. The bin settings the
# authors typed into the toolbox are not recorded in it.
''','''# and RLW_SNR.m, and by the second reader RLW_FFT.m. They settle two points the Methods leave open.
# The Z-score divides by the sample standard deviation (Matlab std, n - 1). The extremes left out of a
# baseline are one maximum and one minimum taken after the bins of both sides are pooled (when the
# number of extremes is 1). They do not settle the scale of the amplitude spectrum (open detail S). The
# settings the authors typed into the toolbox are not recorded in it.
''')
r('''#   The meaning of the "±" after each mean is not stated, so it is not used as a tolerance; every
#   tolerance is 10% of the reported value.
''','''#   S. Scale of the amplitude spectrum, which the paper does not state. It multiplies every amplitude in
#      uV by 1 or 2 and changes no Z-score, F, t, rank test or ratio. (a) abs(fft)/N, doubled, as
#      Letswave 5, the version the paper names, gives when its options to normalize and to keep half
#      the spectrum are both on; (b) abs(fft)/N, not doubled, as Letswave 5 gives with the full spectrum
#      and Letswave 6 by default.
#   The meaning of the "±" after each mean amplitude is not stated, so it is not used as a tolerance;
#   the tolerance is 10% of the reported value. The behavioural means of exp1-task-and-recognition are
#   printed with a named standard deviation, which is their tolerance.
''')
r('''# near 24.5 (every other d printed with an F agrees with 2*sqrt(F*df1/df2)). The PTL contacts are said
# to come from "the same 7 participants" (Results) and from 4 participants (Methods).
''','''# near 24.5 (every other d printed with an F agrees with 2*sqrt(F*df1/df2) to within 0.02). The PTL
# contacts are said to come from "the same 7 participants" (Results) and from 4 participants (Methods).
# The Results list the summed oddball harmonics as "0.571 Hz, 1.714 Hz, 2.285 Hz, and so forth", without
# the second (1.142 Hz); the Methods give 0.571, 1.142 and so on to the sixth, 3.427 Hz, and are followed.
''')
# noise, experiment 1
r('''    Open detail N, and whether an electrode's value is (a) the mean over participants of each one's
    standard deviation ("mean standard deviation of the noise", S1 Fig legend) or (b) the standard
    deviation in the grand-averaged spectrum. Open details A and P.
''','''    Open detail N, and whether an electrode's value is (a) the mean over participants of each one's
    standard deviation or (b) the standard deviation in the grand-averaged spectrum. The S1 Fig legend
    says "mean standard deviation of the noise" without saying whether the mean is over participants or
    over the electrodes of a ROI, so it settles neither. Open details A and P.
''')
r('''  source: Results, Experiment 1, Base frequency responses, paragraph 1; Figure 3A
''','''  source: Results, Experiment 1, Base frequency responses, paragraph 1
''')
# scale
def crit(cid,old,new):
    global s
    i=s.index('- id: '+cid+'\n'); j=s.find('\n- id: ',i+5); b=s[i:j]
    assert b.count(old)==1,(cid,b.count(old))
    s=s[:i]+b.replace(old,new)+s[j:]
crit('exp1-roi-middle-lower','Open details B, A and P.','Open details B, A, P and S.')
crit('exp1-base-roi','Open details B, A and P.','Open details B, A, P and S.')
crit('exp2-scalp-face-name-larger','Open details B, A and P.','Open details B, A, P and S.')
crit('exp2-base-face-only-larger','Open details B, A and P.','Open details B, A, P and S.')
r('''    Z > 1.65 at each of the six harmonics counted as significant. Reproduced when the three counts match;
    partially reproduced when Face Name has more significant harmonics than each control condition but a
    count differs. Open details Z, A and P.
''','''    Z > 1.65 at each of the six harmonics counted as significant. Reproduced when the three counts match
    and the harmonics are those the paper names (second to sixth in Face Name, fifth and sixth in Face
    Only, none in Name Only); partially reproduced when Face Name has more significant harmonics than each
    control condition but a count or a harmonic differs. Open details Z, A and P.
''')
r('''    left with the five right electrodes (one-way ANOVA, as in Experiment 1), and (b) a paired t test over
    the five homologous electrode pairs. Reproduced when all three conditions have p of at least 0.05 under
    (a), the test the paper names for the same question; (b) is shown.''','''    left with the five right electrodes (one-way ANOVA, the test that the degrees of freedom printed for
    Experiment 1 imply), and (b) a paired t test over the five homologous electrode pairs. Reproduced when
    all three conditions have p of at least 0.05 under (a), by that analogy; (b) is shown.''')
crit('exp2-sum-not-lateralized','''  - test: paired t test
    statistic: t = -1.208, d = -0.294
    p: 0.242
    n: 20 participants
''','''  - about: left against right ROI, sum of Face Only and Name Only
    test: paired t test
    statistic: t = -1.208, d = -0.294
    p: 0.242
    n: 20 participants
  - about: noise level, left against right ROI, for the same sum
    test: not named
    p: 0.135
''')
crit('exp2-sum-not-lateralized','''    difference is reported either way. Open''','''    difference is reported either way. The noise comparison (p = 0.135), whose test the paper does not
    name, does not decide. Open''')
r('    tolerance: 9.831\n','    tolerance: 2.05\n')
r('    tolerance: 50.2\n','    tolerance: 59\n')
r('    tolerance: 8.98\n    unit: "%"\n','''    tolerance: 15
    unit: "%"
  criterion: Means over the 12 participants (Methods, same paragraphs). Each tolerance is the standard
    deviation the paper prints with the mean. Reproduced when all three means are within tolerance;
    partially reproduced when one or two are. The window in which a key press counts as a detection is not
    given, and is an open detail of the first two.
''')
r('''    one is. The window in which a key press counts as a detection is not given; if the deposit holds only raw
    presses this blocks the test, as the paper offers no reading of it.
''','''    one is. The window in which a key press counts as a detection is not given, and is an open detail if the
    data hold only raw presses.
''')
r('''    are. The readings are (a) one value per patient and (b) one value per patient and session. The window in
    which a key press counts as a detection is not given.
''','''    are. The readings are (a) one value per patient (7 units) and (b) one value per patient and session (11
    units, as 4 of the 7 did two sessions); neither gives nine. The window in which a key press counts as a
    detection is not given.
''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Opening comment, code read, and new open detail S. The comment said the toolbox settles the amplitude scale as abs(fft)/N, doubled when half the spectrum is kept. In Letswave 5 (LW_FFT.m) both steps are options the user sets, and Letswave 6 (RLW_FFT.m) keeps half the spectrum without doubling it. The paper does not state the scale, so it is now open, with two readings.
  - exp1-roi-middle-lower, exp1-base-roi, exp2-scalp-face-name-larger, exp2-base-face-only-larger. Cite open detail S, since their expected values are in uV and change by a factor of 2 with it.
  - Opening comment, inconsistencies. Added that the Results' list of summed oddball harmonics leaves out 1.142 Hz while the Methods include it, and that the check of the printed d values holds to within 0.02 (d = 2.26 for F(2,22) = 13.87 computes to 2.25).
  - exp1-task-and-recognition. The tolerances were 10% although the paper prints a standard deviation for each mean, and the protocol uses the stated spread when there is one. Now 2.05, 59 and 15. Added a criterion that says so and names the detection window as open. The opening comment on tolerances was changed to match.
  - exp1-roi-noise-equal. The S1 Fig legend was cited for a mean over participants. It says only "mean standard deviation of the noise", so it supports neither reading, and the criterion now says this.
  - exp1-base-harmonics. Removed Figure 3A from the source; it shows the sum of six harmonics, not the significance of each.
  - exp2-scalp-harmonics-by-condition. The criterion compared only the counts, while the statement and the paper name which harmonics are significant. It now requires those harmonics.
  - exp2-roi-noise-equal. The criterion said the paper names a one-way ANOVA for the same question. The paper names no test there; the ANOVA is inferred from F(2,6). Reworded.
  - exp2-sum-not-lateralized. Added the noise comparison the paper prints with this result (p = 0.135), which no claim recorded. It does not decide.
  - exp2-task-equal. Removed the instruction that a missing detection window blocks the test. The window is an open detail, and whether to block is the author's decision.
  - seeg-task-equal. Added the number of units each reading gives (7 and 11), neither of which is the nine that F(2,16) implies.
  - Open. The printed F(2,38) = 5.996 of exp2-roi-face-name-larger does not agree with its p < 0.001 and d = 2.27; the paper does not let one tell which is wrong.
  - Open. The units behind F(2,16) in seeg-task-equal cannot be recovered from the paper.
  - Open. exp1-topography and exp2-subtraction-left-lateralized rest on maps without a test. The rules that judge them (the largest channel of each hemisphere, the left ROI against the right) use the paper's ROIs but are not the paper's own measures.
  - Open. The cuts for a partial outcome (three of four harmonics, more than half of the values) are the first reader's, not the paper's.
  - Open. No claim covers the right middle occipital topography of the base response (Fig 3A, S4 Fig), described without a test, or the Experiment 2a questionnaire (89.25% of the famous faces known). Both are secondary, and the base ROI claims cover the quantified part of the first.
'''
open(p,'w',encoding='utf-8').write(s)
E
python $TMPDIR/fix.py && python tools/claims_check.py claims/volfart-2020.yaml paper/*.txt; git diff --stat; grep -n "—\|\brather\b" claims/volfart-2020.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/volfart-2020.yaml'))
print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes']].count('str'),d['checks'][0]['date'])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/volfart-2020.yaml: 39 claims, 39 quotes, 65 statistical values, 0 problems`

I read all 39 claims against the full text and checked the toolbox code at the cited commits. The statements, quotes, p-values, expected values and SEEG contact names match the paper. No claim comes from another source. The file is **ready for an attempt** (`ready: true`).

## Changes
- **Amplitude scale (opening comment, new open detail S):** the file said the toolbox settles this, but it does not.
  - In Letswave 5, normalizing and keeping half the spectrum (which doubles it) are user options. Letswave 6 keeps half without doubling.
  - The paper does not state the scale, so μV values could differ by a factor of 2. Both readings are now listed.
  - `exp1-roi-middle-lower`, `exp1-base-roi`, `exp2-scalp-face-name-larger` and `exp2-base-face-only-larger` now cite it.
- **Opening comment, inconsistencies:** added that the Results list of summed harmonics omits 1.142 Hz, while the Methods include it. The check of printed d values is now stated as holding to within 0.02.
- **`exp1-task-and-recognition`:** tolerances are now the paper's printed standard deviations (2.05, 59, 15) instead of 10%, and it has a criterion.
- **`exp1-roi-noise-equal`:** the S1 Fig legend was cited for a mean over participants, which it does not say.
- **`exp1-base-harmonics`:** removed Figure 3A as a source, because it shows only the summed response.
- **`exp2-scalp-harmonics-by-condition`:** the criterion now requires the harmonics the paper names, not only their counts.
- **`exp2-roi-noise-equal`:** the ANOVA is now described as inferred from the degrees of freedom, since the paper names no test.
- **`exp2-sum-not-lateralized`:** added the unrecorded noise comparison (p = 0.135), which does not decide the outcome.
- **`exp2-task-equal`:** removed an instruction to block the test, which is the author's decision.
- **`seeg-task-equal`:** added the number of units under each reading (7 and 11).

## Still open
- The printed F(2,38) = 5.996 in `exp2-roi-face-name-larger` does not fit its p < 0.001 and d = 2.27.
- F(2,16) in `seeg-task-equal` implies nine units, which neither reading gives.
- `exp1-topography` and `exp2-subtraction-left-lateralized` rest on maps without a test, so their decision rules are not the paper's own.
- The cuts for a partial outcome are the first reader's, not the paper's.
- Two secondary findings have no claim: the right middle occipital map of the base response, and the Experiment 2a questionnaire (89.25% of famous faces known).

I did not look at the dataset's data, and nothing was committed or pushed.

## End of run

16 turns, 2 minutes, $1.43 at API prices, result: success.
