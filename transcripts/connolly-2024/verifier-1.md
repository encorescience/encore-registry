# connolly-2024 · verifier-1 · run 52208095164

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100; wc -c paper/* 2>/dev/null; cat *claims* 2>/dev/null; cat docs/archives/* docs/protocol.md 2>/dev/null | wc
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat connolly-2024.yaml; cat stimblocks.py
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c29a3955-fcd6-446a-8181-decfc1387158/tool-results/b6n22tnre.txt

Preview (first 2KB):
# Claims for Connolly, Piallat, Sendi, Mahmoudi, Higgins, Gutekunst, Devergnas & Gross (2024),
# "Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal
# lobe seizures", Heliyon, doi:10.1016/j.heliyon.2024.e34257, tested on DANDI:001054.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record as flattened from Europe PMC JATS (PMC11296028), in full, and
# the supplement mmc1.docx: Supplementary Figure 1 and Tables S1 to S5. The docx is the authors'
# manuscript with tracked changes; it was read with insertions kept and deletions left out, and its
# Methods and Results match the article. Figures 3 and 4 were read from the images in the docx.
# Each is there twice: the image under a tracked deletion has other significance marks and was
# not used. No PDF was supplied. Of the dataset, only the archive's title and description were read.
#
# Code. The paper links none. It says only that all analyses were run in SPSS v.27. Where the
# Methods name a procedure and no option, SPSS 27's documented default is the first reading
# (IBM, GENLIN, MODEL and REPEATED subcommands: normal distribution, identity link, independent
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_connolly_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text'])[:9000])
        elif 'data' in o:
            print('--DATA--',list(o['data'])); print(''.join(o['data'].get('text/plain',''))[:6000])
        else: print('--ERR--',str(o)[:1500])
E
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c29a3955-fcd6-446a-8181-decfc1387158/tool-results/bnnadfolx.txt

Preview (first 2KB):
=== [0] markdown
# Stimulation blocks of Connolly et al. (2024) in dandiset 001054

**Paper.** Connolly MJ, Piallat B, Sendi M, Mahmoudi B, Higgins MK, Gutekunst CA, Devergnas A, Gross RE
(2024). Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal
lobe seizures. *Heliyon*. [doi:10.1016/j.heliyon.2024.e34257](https://doi.org/10.1016/j.heliyon.2024.e34257).
The claims were written from the version of record (Europe PMC, PMC11296028) and its supplement.

**Dataset.** [DANDI:001054](https://dandiarchive.org/dandiset/001054/0.240701.1903), version
0.240701.1903. The paper's data statement cites this version, and it is the only published one. The
draft has more files, which are not published. They are read here only to say what a later version may
fix, and for one variant marked as such. No outcome rests on them.

**What this notebook can test.** The files hold raw field potentials of one of the paper's four animals.
They hold no seizure marks, and the claims file says that a test of the seizure findings needs the
authors' marks, as the paper gives no detection rule. What the traces do show is the stimulation
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 connolly-2024.yaml
```

```
# Claims for Connolly, Piallat, Sendi, Mahmoudi, Higgins, Gutekunst, Devergnas & Gross (2024),
# "Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal
# lobe seizures", Heliyon, doi:10.1016/j.heliyon.2024.e34257, tested on DANDI:001054.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record as flattened from Europe PMC JATS (PMC11296028), in full, and
# the supplement mmc1.docx: Supplementary Figure 1 and Tables S1 to S5. The docx is the authors'
# manuscript with tracked changes; it was read with insertions kept and deletions left out, and its
# Methods and Results match the article. Figures 3 and 4 were read from the images in the docx.
# Each is there twice: the image under a tracked deletion has other significance marks and was
# not used. No PDF was supplied. Of the dataset, only the archive's title and description were read.
#
# Code. The paper links none. It says only that all analyses were run in SPSS v.27. Where the
# Methods name a procedure and no option, SPSS 27's documented default is the first reading
# (IBM, GENLIN, MODEL and REPEATED subcommands: normal distribution, identity link, independent
# working correlation, robust covariance). That the authors kept the defaults is not stated.
#
# Data the paper used. Four adult rhesus macaques.
#   GIN cohort: 2 males (GIN-1, GIN-2), 3 hemispheres (GIN1-R, GIN1-L, GIN2-R); two 4-contact ring
[... 552 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 connolly-2024.yaml
```

**Agent calls Bash**

```bash
cat stimblocks.py
```

```
"""Load dandiset 001054 (Connolly et al. 2024) and find its stimulation blocks from their artifacts.

The files hold raw traces only: no seizure marks, no stimulation times, no setting names. Everything
here is inferred from the stimulation artifact.

Where the parameters come from
- Contacts chan33 to chan56. Consistent with the paper (Methods, Surgery: two electrodes of 12
  contacts). The files do not say which channel is which contact. The assumption is supported by the
  artifact, which is large on all 24, and no result needs the order of the contacts.
- Pulses per second of each setting, from Methods, Stimulation paradigms: Full ADMES is 12 programs in
  1/7 s (84 per s, 11.9 ms apart), Ring ADMES 4 programs in 1/7 s (28 per s, 35.7 ms), Wide Ring and
  Dual Ring 2 programs in 1/31 s (62 per s, 16.1 ms).
- A block of 20 min of stimulation, 5 s on and 5 s off, with 10 min before and after, from Methods,
  Seizure experiments. The files show a train every 10.5 s, so 10.5 s is used to find the blocks (the
  notebook prints the scan of periods).
- Conventions of this attempt, not from the paper: the 5 min window, the 0.5 cut on the periodic
  share, the 15 min minimum length, the 0.7 cut on the autocorrelation
  and the 10% margin on a pulse interval. The notebook shows how the counts change with the cuts.
"""
import hashlib
[... 199 more lines not kept]
```

```
the pre and stim periods for any
    of the three settings.
  source: Results, first section, paragraph 2; Figure 3D
  quote: Combining the data from all three hemispheres, we found no significant difference between
    pre and stim periods for any of the simulation patterns tested
  criterion: A claim of absence, judged on the paper's test, the phase test of the opening comment
    (Methods, Statistics), pre against stim with Sidak adjustment at p < 0.05, for three metrics
    by three settings. Open details O1 to O4 are run in every reading; the outcome rests on the
    test as the paper words it, with the animal as cluster and the SPSS defaults, and the others
    are shown. Reproduced when none of the nine comparisons is significant; not reproduced when
    any is. The nine differences are reported with their size.
- id: tables2-gin-other-phase-effects-absent
  statement: In the GIN cohort the overall effect of phase was not significant for any metric with
    20 Hz or 125 Hz Dual Ring stimulation, nor for mean seizure duration with 7 Hz Ring ADMES.
  source: Table S2, GIN rows
  inferred: Read from the p-values of Table S2; no sentence of the paper states these seven
    results.
  statistics:
  - about: 7 Hz Ring ADMES, mean duration
    test: GEE, overall effect of phase (Table S2)
[... 259 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/c29a3955-fcd6-446a-8181-decfc1387158/tool-results/bnnadfolx.txt"
}
```

```
1	
2	=== [0] markdown
3	# Stimulation blocks of Connolly et al. (2024) in dandiset 001054
4	
5	**Paper.** Connolly MJ, Piallat B, Sendi M, Mahmoudi B, Higgins MK, Gutekunst CA, Devergnas A, Gross RE
6	(2024). Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal
7	lobe seizures. *Heliyon*. [doi:10.1016/j.heliyon.2024.e34257](https://doi.org/10.1016/j.heliyon.2024.e34257).
8	The claims were written from the version of record (Europe PMC, PMC11296028) and its supplement.
9	
10	**Dataset.** [DANDI:001054](https://dandiarchive.org/dandiset/001054/0.240701.1903), version
11	0.240701.1903. The paper's data statement cites this version, and it is the only published one. The
12	draft has more files, which are not published. They are read here only to say what a later version may
13	fix, and for one variant marked as such. No outcome rests on them.
14	
15	**What this notebook can test.** The files hold raw field potentials of one of the paper's four animals.
16	They hold no seizure marks, and the claims file says that a test of the seizure findings needs the
17	authors' marks, as the paper gives no detection rule. What the traces do show is the stimulation
18	artifact, so the blocks of stimulation can be found and counted for that animal.
19	
20	No random numbers are drawn in this notebook.
[... 488 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.heliyon.2024.e34257.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/x; python3 - <<'E'
import json,base64,os,zipfile,re
nb=json.load(open('reproduce_connolly_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i,c.get('id'),c['metadata'],c.get('execution_count'))
    for o in c.get('outputs',[]):
        if 'data' in o and 'image/png' in o['data']: open(os.environ['TMPDIR']+'/x/f.png','wb').write(base64.b64decode(o['data']['image/png']))
z=zipfile.ZipFile('paper/10.1016-j.heliyon.2024.e34257.supp-mmc1.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'<w:del .*?</w:del>','',x,flags=re.S)
x=x.replace('</w:tc>',' | ').replace('</w:tr>','\n').replace('</w:p>',' \n')
t=re.sub(r'<[^>]+>','',x); t=re.sub(r' \n \| ',' | ',t)
i=t.find('Table S1'); print(len(t)); 
for m in re.finditer('Table S1|Supplementary Figure|blocks',t): print(m.start(),t[max(0,m.start()-100):m.start()+150].replace('\n','/'))
open(os.environ['TMPDIR']+'/x/s.txt','w').write(t)
E
echo $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001054/versions/" | head -c 1500; echo
curl -s "https://api.dandiarchive.org/api/dandisets/001054/versions/0.240701.1903/" | head -c 5000; echo
for v in 0.240701.1903 draft; do curl -s "https://api.dandiarchive.org/api/dandisets/001054/versions/$v/assets/?page_size=1000" | python3 -c "
import json,sys,collections
d=json.load(sys.stdin);r=d['results'];print(d['count'],d['next'],collections.Counter((a['path'].split('/')[0],a['path'].rsplit('.')[-1]) for a in r),sum(a['size'] for a in r)/1e9)
print([a['path'] for a in r if not a['path'].endswith('.nwb')])"; done; python3 -c "import remfile,h5py,numpy,scipy"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/x; python3 - <<'E'
t=open('s.txt').read(); i=t.find('Table S1: Stim'); print(t[i:i+6500])
E
python3 -c "import h5py" ; python3 -c "import numpy,scipy,matplotlib;print('ok')"; pip --version
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/f.png"
}
```

```
Table S1: Stimulation intensities used during PCN induced seizures. All numbers are in µA. 
 
 | 7 Hz Ring ADMES | 20 Hz Dual Ring | 125 Hz Dual Ring  |  | 
GIN 1 - R | 400 | N.A. | 400 |  | 
GIN 1 - L | 300 | 800-1500 | 300 |  | 
GIN 2 | 100 | 800-1500 | 100 |  | 
 |  |  |  |  | 
 | 7 Hz Full ADMES | 7 Hz Ring ADMES | 31 Hz Wide Ring | 31 Hz Dual Ring | 
EPC 1  | 200 | 500 | 500 | 500 | 
EPC 2  | 300 | 1100 | 800 | 800 | 
 
 
 
 
 
Table S2: Results of GEE models testing for changes from pre – to – stim – to post stimulation periods within each stimulation condition. P-values reported, p&lt;.050 indicated in bold.  
 
 
 |  | # seizure / min | Mean seizure duration | Time spent in seizure/min | 
GIN | 7 Hz Ring ADMES | 0.006 | 0.101 | 0.035 | 
[... 127 more lines not kept]
```

Result: no output.

**Agent**

The archive's file list matches the notebook's counts. Next I'm testing the helper functions on synthetic trains, which needs numpy in a temporary directory.

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/lib numpy scipy h5py 2>&1 | tail -3; grep -c '^- id:' connolly-2024.yaml
cat > $TMPDIR/x/t.py <<'E'
import sys,types,os
T=os.environ['TMPDIR']; sys.path[:0]=[T+'/lib',' sys.modules['remfile']=types.ModuleType('remfile')
import numpy as np, stimblocks as sb
rng=np.random.default_rng(0)
def rec(period,on,rate,start=300,dur=1200,total=2400):
    t=np.arange(total)+0.; p=[]
    for a in np.arange(start,start+dur,period): p.append(np.arange(a,a+on,1/rate))
    p=np.concatenate(p); cnt=np.histogram(p,np.arange(total+1))[0]
    lev=30*np.exp(.2*rng.standard_normal(total))+cnt*40
    return dict(session='2020-01-01-1',url='',path='x',start='2020-01-01T00:00:00',minutes=40,level=np.c_[t,lev],pulses=p)
for P in (9,10,10.2,10.4,10.5,10.6,10.8,11,12):
    r=rec(P,5,62); b=sb.find_blocks(r); print('period',P,[(round(x['start_min'],2),round(x['stim_min'],2)) for x in b],'max share@10.5',sb.periodic_share(r['level'])[:,1].max().round(2))
r=rec(1200,1200,62); print('continuous',len(sb.find_blocks(r)))
# rate sensitivity: train threshold 60 pulses in 5 s
for rate in (7,14,28,62,84): print('rate',rate,[(round(x['start_min'],2),round(x['stim_min'],2)) for x in sb.find_blocks(rec(10.5,5,rate))])
def ac(prog,cyc,amps):
    n=8000; s=np.zeros(n+400)
    for k in range(int((n/2000)*cyc)+1):
        for j in range(prog):
            i=int(round((k/cyc+j/(prog*cyc))*2000)); s[i:i+2]+=amps[j]
    z=s[:n]-s[:n].mean(); return np.correlate(z,z,'full')[n-1:]/z.dot(z)
for nm,prog,cyc in (('full',12,7),('ring',4,7),('31',2,31)):
    for sd in (0,.3,.8):
        out=[]
        for _ in range(20):
            a=np.clip(1+sd*rng.standard_normal(prog),.05,None); iv=sb.shortest_interval(ac(prog,cyc,a)); out.append((iv,sb.setting_of(iv)))
        from collections import Counter; print(nm,sd,Counter(out))
for iv in (7,7.5,11,34,45,np.nan): print(iv,sb.setting_of(iv))
E
python3 $TMPDIR/x/t.py; rm -rf __pycache__
python3 - <<'E'
# Block-count weights implied by Tables 2 and S5 (EPC1 share)
d={'Full':[(.446,)],}
S={'Full time':[(6.79,5.49,6.07),(8.16,6.50,7.33),(8.02,4.58,6.30)],'Ring time':[(4.67,8.0,6.33),(3.15,10.25,6.70),(4.61,6.42,5.52)],
'Wide time':[(9.15,5.53,6.89),(8.17,7.40,7.69),(12.92,6.23,8.74)],'Dual time':[(5.78,12.94,8.17),(5.45,10.86,7.07),(10.87,13.11,11.54)]}
for k,v in S.items(): print(k,[round((m-b)/(a-b),3) for a,b,m in v])
E
```

```
20
period 9 [] max share@10.5 0.03
period 10 [] max share@10.5 0.13
period 10.2 [] max share@10.5 0.22
period 10.4 [(np.float64(5.0), np.float64(20.02))] max share@10.5 0.69
period 10.5 [(np.float64(5.0), np.float64(20.03))] max share@10.5 0.85
period 10.6 [(np.float64(5.0), np.float64(20.05))] max share@10.5 0.69
period 10.8 [] max share@10.5 0.22
period 11 [] max share@10.5 0.13
period 12 [] max share@10.5 0.04
continuous 0
rate 7 [(np.float64(3.5), np.float64(23.0))]
rate 14 [(np.float64(5.0), np.float64(20.03))]
rate 28 [(np.float64(5.0), np.float64(20.03))]
rate 62 [(np.float64(5.0), np.float64(20.03))]
rate 84 [(np.float64(5.0), np.float64(20.03))]
full 0 Counter({(np.float64(12.0), '7 Hz Full ADMES'): 20})
full 0.3 Counter({(np.float64(12.0), '7 Hz Full ADMES'): 19, (np.float64(59.5), 'none of the four'): 1})
full 0.8 Counter({(nan, 'none of the four'): 11, (np.float64(71.5), 'none of the four'): 3, (np.float64(12.0), '7 Hz Full ADMES'): 2, (np.float64(59.5), 'none of the four'): 2, (np.float64(47.5), 'none of the four'): 2})
ring 0 Counter({(np.float64(35.5), '7 Hz Ring ADMES'): 20})
[... 15 more lines not kept]
```

**Agent**

**A. Outcomes**

The claims file has 20 claims. Only epc-sessions-blocks gets any computation, and for one animal. I judge all 20 blocked. I queried the DANDI API: version 0.240701.1903 has 117 NWB files, all `sub-Dory`, and no other file type. The draft has 302 files: Dory 117, EPCNHP1 107, EPCNHP2 78.

| Claim | Outcome | Reason |
|---|---|---|
| epc-sessions-blocks | blocked (data_missing) | Only one of two EPC animals is published, so 16 sessions, 2 animals and 48 blocks cannot be checked. For the female, cell 14 finds 26 blocks on 8 days, 23 with a pulse interval of a paper setting (7 Hz Full 6, 7 Hz Ring 4, 31 Hz 13). This does not contradict the paper. Full and Ring meet the minimum of 3; Wide and Dual Ring are not separated. |
| gin-sessions-blocks | blocked (data_missing) | No file comes from the GIN cohort (two males, 500 Hz). Cells 3 and 7 show one female at 2000 Hz. |
| suppfig1-ring-admes-artifact-fluctuation | blocked (data_missing) | The criterion needs GIN sessions, and none exist in the version or the draft. |
| table1-gin-seizure-metrics | blocked (data_missing) | No GIN recordings and no seizure marks (cells 7, 8). |
| fig3d-gin-ring-time-stim-above-post | blocked (data_missing) | As for Table 1. |
| fig3d-gin-ring-frequency-stim-above-post | blocked (data_missing) | As for Table 1. |
| fig3d-gin-ring-frequency-post-below-pre | blocked (data_missing) | As for Table 1. |
| fig3d-gin-no-pre-stim-difference | blocked (data_missing) | As for Table 1. |
| tables2-gin-other-phase-effects-absent | blocked (data_missing) | As for Table 1. |
| tables4-gin-settings-do-not-differ | blocked (data_missing) | As for Table 1. |
| table2-epc-seizure-metrics | blocked (data_missing) | Cell 8 lists every dataset kind, and none holds seizure times. The claims file requires the authors' marks because the paper gives no detection rule. One of two animals is also missing. |
| fig4d-epc-full-frequency-stim-above-pre | blocked (data_missing) | As for Table 2. |
| fig4d-epc-ring-frequency-stim-above-post | blocked (data_missing) | As for Table 2. |
| tables2-epc-other-phase-effects-absent | blocked (data_missing) | As for Table 2. |
| tables4-epc-settings-do-not-differ | blocked (data_missing) | As for Table 2. |
| post-stimulation-decrease-both-cohorts | blocked (data_missing) | Both claims it depends on are blocked. |
| no-therapeutic-effect | blocked (data_missing) | It needs the pre against stim tests of both cohorts. |
| pcn-volume | blocked (data_missing) | No injection volume in any dataset or in the version metadata. |
| seizure-behaviour | blocked (data_missing) | No notes or video; session descriptions are empty (cell 8). |
| fig3c-fig4c-electrode-placement | blocked (data_missing) | No histology images; electrode location is "unknown" (cell 9). |

**Could any blocked claim be partly tested?** Not under the claims file.
- The female's raw LFP could feed a seizure detector and be compared with her rows in Table S5, but the detector would be the analyst's own. The notebook is right not to run one.
- The unpublished draft adds the EPC male's LFP, still without marks. It adds nothing for GIN.

**B. Problems**

None changes an outcome, because the missing animal and missing marks decide every claim. Items 1 to 4 affect how far the count for the female can be trusted.

1. [does not affect a conclusion] `periodic_share`, `find_blocks`, cells 13 to 15: the block finder only sees trains near 10.5 s.
   - On synthetic 20 min blocks it found periods of 10.4 to 10.6 s and missed 9, 10, 10.2, 10.8, 11 and 12 s. The paper's own 5 s on, 5 s off (10.0 s) would be missed.
   - The 10.5 s value was scanned in three files that all have blocks. The cell comment says "one file per day that has stimulation", but there are 8 block days.
   - Cell 15 varies the cut and the length, never the period, so its constant 26 does not test this.
2. [does not affect a conclusion] Cells 17 and 18: a likely stimulation period is not explained. File 2020-10-30-004 has 27,750 pulses, and the figure shows about 20 min of strong intermittent artifact. It is listed only among "other files with over 3000 pulses". Its period was not measured, so 26 may be an undercount.
3. [does not affect a conclusion] Cell 17: the list of continuous stimulation is incomplete. The figure shows about 20 min of sustained high line length late on 2021-03-01. This matches 2021-03-01-006, with 21,485 pulses, or about 17 per s. The filter of more than 20 pulses per s probably dropped it.
4. [does not affect a conclusion] Cells 14 and 20: "days with a block" is set beside the paper's 16 PCN sessions. No file shows that penicillin was injected on a given day, and the notebook does not state this as an assumption.
5. [does not affect a conclusion] Cells 14 and 17: three blocks with a 7.0 ms interval are "none of the four" and left unexplained. Reporting both 26 and 23 is the right treatment.
6. [does not affect a conclusion] Cell 16: the 31 Hz grouping does not identify Wide or Dual Ring. Two groups give 10 and 3, three give 7, 3 and 3, and neither number is justified. The notebook does not claim an identification.
7. [does not affect a conclusion] `shortest_interval`, `setting_of`: these are fragile when programs differ in amplitude.
   - In synthetic 31 Hz trains with unequal pulses, the full cycle (32.5 ms) was often returned and labelled 7 Hz Ring ADMES, because the 10% margin reaches down to 32.1 ms.
   - The published Ring blocks read 36.0 ms, so they are not this error.
   - The draft male's 34.0 ms and 11.0 ms blocks are accepted only through the wide margin.
8. [does not affect a conclusion] `stimblocks.py` docstring: it says the artifact "is large on all 24" contacts. No output shows this.
9. [does not affect a conclusion] Cell 10: "same stored bytes" rests on one chunk per file plus start time and length. That is strong evidence of duplication, not a full comparison.
10. [does not affect a conclusion] `snippet`: it indexes the longest series by file time and ignores that series' start time. This would be wrong for split files. No published block is in one.
11. [does not affect a conclusion] Claims file, epc-sessions-blocks: read literally, "not reproduced otherwise" would apply when only one animal is available. The criterion should say that a missing animal means blocked.
12. [does not affect a conclusion] Claims file, pcn-volume: it has expected values but no criterion.

Checks that passed:
- Every number derives from loaded data; there is no model training, so leakage does not arise.
- Pulse intervals of 11.9, 35.7 and 16.1 ms follow from the paper's Methods.
- On 10.5 s synthetic trains at 14 to 84 pulses per s, block start and length were recovered correctly. With equal pulse amplitudes, all three pulse patterns were classified correctly.
- Taking the animal as EPC 2 is reasonable, given sex, sampling rate and the draft's name for the same recordings.
- The draft is kept as a variant and decides nothing.
- I found no misreading of the paper in the claims file that changes how a claim is judged. The conflicts I checked are real: the abstract against the Results, the swapped blocks and the 2.20 in Table S5, and the Table S3 durations.

**C. What I could not check**

- Whether 2020-10-30-004 is an intermittent block. A period scan of every file with over 3000 pulses, with train length and train spacing, would settle it.
- Whether any block has a 10.0 s period. Rerunning `find_blocks` over periods of 9 to 12 s would show this.
- What the 7.0 ms pattern is. The autocorrelation, pulses per second and a short trace for each pattern would help.
- Which 31 Hz blocks are Wide and which are Dual Ring. The contact profiles were computed but not printed. The analog inputs `ainp1` to `ainp5` were listed and never examined; a plot of them during a block would show whether they carry a stimulation signal.
- Whether the female's count agrees with the paper's own tables. Tables 2 and S5 imply shares of blocks per animal (EPC 1 to EPC 2 about 1:1 for Full and Ring, 3:5 for Wide, 7:3 for Dual). The notebook could compare its counts with these.
- The raw traces, since I did not stream data. `docs/protocol.md` and `docs/archives/` were not among the files supplied, so I worked from the instructions given to me.

## End of run

14 turns, 2 minutes, $1.04 at API prices, result: success.
