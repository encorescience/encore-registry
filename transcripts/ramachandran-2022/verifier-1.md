# ramachandran-2022 · verifier-1 · run 48464427653

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null; wc -c *
```

```
Exit code 1
total 264
drwxr-xr-x 6 runner runner    4096 Dec 10 03:38 .
drwxr-xr-x 8 runner runner    4096 Dec 10 03:38 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 03:26 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 03:26 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 10 03:38 .claude
-rw-r--r-- 1 runner runner       0 Dec 10 03:38 .env
-rw-r--r-- 1 runner runner       0 Dec 10 03:38 .env.development
-rw-r--r-- 1 runner runner       0 Dec 10 03:38 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 10 03:38 .env.local
-rw-r--r-- 1 runner runner       0 Dec 10 03:38 .env.production
-rw-r--r-- 1 runner runner       0 Dec 10 03:38 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 10 03:38 .env.test
-rw-r--r-- 1 runner runner       0 Dec 10 03:38 .env.test.local
drwx------ 2 runner runner    4096 Dec 10 03:38 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 03:26 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 03:26 .github
-rw-r--r-- 1 runner runner       0 Dec 10 03:38 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 03:26 .idea
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "ramachandran-2022.yaml"
}
```

```
1	# Claims for Ramachandran, Niu, Yu & He (2022) on dandiset 000173.
2	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
3	# protocol as stated in docs/protocol.md.
4	# Source: the author manuscript as served by PubMed Central (PMC9514023), full text flattened from
5	# JATS: Abstract, Introduction, Methods, Results, Discussion, Conclusions and figure legends. No
6	# PDF was supplied, so the figures themselves (the neuron and pair counts printed under each
7	# violin in Figures 3B, 4A and 5B to 5D, the layer depths of Figure 1B, the bars of Figure 4B)
8	# were not read. The paper cites no supplement. It links no analysis code ("custom code in
9	# MATLAB (R2019a)", Methods, Electrophysiological Preprocessing and Analysis), so no code was read.
10	# Its Data availability statement says only that the data will be made public; the dandiset
11	# description names this paper.
12	#
13	# Data the paper used, as it reports them (Methods, Setup and Experimental Design). Thirty adult
14	# male Wistar rats under isoflurane (2% during recording). A 32-channel single-shank
15	# three-column probe (A1x32-Poly3-10mm-50-177) in S1HL, inserted at 30 degrees. Peripheral
16	# electrical stimulation (TENS, 65 us pulses, 5 to 11 mA) of the right hind limb once every 5 s;
17	# stimulus onsets taken from the artifact on needle EMG electrodes. Each session is 30 min of
18	# peripheral stimulation (about 360 trials), 5 min of ultrasound, then 60 min of peripheral
19	# stimulation (about 720 trials). Ultrasound f0 0.5 MHz, PRF 3 kHz, tone burst 200 us, total duty
20	# cycle 36%, 114 kPa peak-to-peak through the skull, delivered at an SRF of 10, 50, 75, 100 or
[... 414 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tfus.py"
}
```

```
1	"""Loading and measures for Ramachandran, Niu, Yu & He (2022) on dandiset 000173.
2	
3	The dandiset holds, per NWB file, only a units table of spike times. It has no stimulus
4	times, no ultrasound times, no electrode positions and no condition labels other than the
5	file's identifier ("BH249_100sham"). This module recovers what the analysis needs from the
6	spike times themselves, and says so at each step:
7	
8	- Copies. Each recording is deposited two or three times under different asset paths
9	  (identical spike times). `distinct_recordings` keeps one asset per recording.
10	- Session layout. Each file holds the file's own ultrasound session followed by the
11	  animal's sham session, which is also held, sorted separately, in the animal's other
12	  files (`shared_region`). Within a session the 30 min before and the 60 min after
13	  ultrasound were recorded as separate blocks and joined, so the peripheral stimulus
14	  train (one pulse every 5 s, Methods, Setup and Experimental Design) changes phase where
15	  they join (`phase_change_points`). That join is taken as the end of ultrasound.
16	- Stimulus times. The EMG artifact times the paper used (Methods, Setup and Experimental
17	  Design: "the artifact from the electrical stimulus onset was recorded and detected") are
18	  not in the dandiset. Within each block the stimulus is taken as strictly periodic, as the
19	  paper reports ("observed exactly 5 seconds apart"), and its phase is set at the onset of
20	  the population response (`stimulus_times`). This is an assumption; a shift of the
[... 463 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_ramachandran_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:5000])
            if 'image/png' in d: print('[image]')
        elif o.get('output_type')=='error': print('ERR',o['ename'],o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1403 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	==================== 0 markdown
2	# Reproducing Ramachandran, Niu, Yu & He (2022) from dandiset 000173
3	
4	**Paper.** S. Ramachandran, X. Niu, K. Yu, B. He, "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex", *Journal of Neural Engineering* 19 (2022), doi:10.1088/1741-2552/ac889f.
5	
6	**Text read.** The claims file (`claims/ramachandran-2022.yaml`) was written from the author manuscript served by PubMed Central (PMC9514023): main text, Methods, figure legends; no supplement. The paper links no code.
7	
8	**Dataset.** DANDI:000173, "Neural Spiking Data in Primary Somatosensory Cortex before and after Transcranial Focused Ultrasound Stimulation in Rats", pinned at version **0.220927.0404** (doi:10.48324/dandi.000173/0.220927.0404). The paper cites no version (its Data availability statement says only that the data will be made public). The archive has two published versions, 0.220820.1811 and 0.220927.0404; their asset lists have the same 118 paths and sizes (checked in the cell `version-compare` below), so the most recent published version is pinned, as docs/protocol.md asks when the paper cites none.
9	
10	**What the files hold.** Each NWB file holds only a units table of spike times. There are no stimulus times, no ultrasound times, no electrode positions and no condition labels other than the file identifier (`BH249_100sham`). This notebook recovers the session layout and the stimulus times from the spikes (see the helper `tfus.py` and the sections below); every result rests on that recovery, which is stated as an assumption.
11	
12	| claim | tested here | reason if blocked |
13	|---|---|---|
14	| fig3a-psth-shape | yes | |
15	| fig3b-ultrasound-increase-vs-sham | yes | |
16	| fig3b-sham-no-increase | yes | |
17	| fig3b-10hz-highest | yes | |
18	| fig3b-75hz-least | yes | |
19	| fig3b-control | no | no control sessions in the dataset (data_missing) |
20	| control-vs-sham-firing | no | no control sessio
[... 406 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 427,
 "limit": 450
}
```

```
427	25  BH250_125sham    us   52.775   42.208      15.550        6.692        5.308         7.050     5.0
428	26  BH250_125sham  sham   35.717   27.867      14.858        5.017        4.950        14.358     5.0
429	27   BH250_50sham    us   10.658   10.083       3.375        2.025        1.108         2.050     5.0
430	28  BH251_100sham    us   34.075   14.650      11.792        2.800        7.308        21.650     5.0
431	29  BH251_100sham  sham  102.242    7.675      23.833        2.917        1.858        39.150     5.0
432	30   BH251_50sham    us   42.508    5.242      15.317        0.200        1.525        18.925     5.0
433	31   BH251_50sham  sham   77.217    6.308      18.717        3.833        1.025        21.650     5.0
434	32  BH252_100sham    us   12.183    8.033       3.733        1.217        1.183         3.992     5.0
435	33  BH252_100sham  sham    9.258    4.542       2.292        0.892        0.742         2.433     5.0
436	34   BH252_50sham    us    7.200    1.600       2.567        0.967        0.317         2.100     5.0
437	35   BH252_50sham  sham    4.808    1.300       2.058        0.258        0.233         2.192     5.0
438	36  BH253_100sham    us    7.600    0.975       3.975        0.058        0.450         1.300     5.0
439	37  BH253_100sham  sham    6.830    0.426       2.392        0.042        0.092         1.550     5.0
440	38   BH253_10sham    us    9.608    4.683       2.467        1.400        0.375         0.908     5.0
441	39   BH253_10sham  sham    7.008    0.458       2.200        0.058        0.100         2.675     5.0
442	40   BH254_10sham    us    2.425    0.200       2.025        0.008        0.083         2.317     5.0
443	41   BH254_10sham  sham    4.350    0.358       3.717        0.192        0.408         3.667     5.0
444	42  BH254_100sham    us    5.683    0.850       4.183        0.017        0.092         4.258     5.0
445	43  BH254_100sham  sham    4.233    0.433       3.592        0.233        0.450         
[... 431 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 876,
 "limit": 530
}
```

```
876	    t["significant"] = t.p_corr < 0.05
877	    print(fam_name); print(t[["a", "b", "mean_a", "mean_b", "p", "p_corr", "significant"]].to_string(index=False))
878	--OUT--
879	SRF means: {'10': np.float64(0.2993), '50': np.float64(0.0325), '75': np.float64(0.1784), '100': np.float64(0.1984), '125': np.float64(0.1378)} | lowest: 50
880	B1 x21
881	 a    b   mean_a    mean_b            p       p_corr  significant
882	75 sham 0.178436 -0.091705 2.096547e-11 4.402749e-10         True
883	75   10 0.178436  0.299297 4.676070e-01 1.000000e+00        False
884	75   50 0.178436  0.032489 7.852231e-04 1.648968e-02         True
885	75  100 0.178436  0.198402 2.530410e-01 1.000000e+00        False
886	75  125 0.178436  0.137842 1.293482e-01 1.000000e+00        False
887	B2 x5
888	 a    b   mean_a    mean_b            p       p_corr  significant
889	75 sham 0.178436 -0.091705 2.096547e-11 1.048274e-10         True
890	75   10 0.178436  0.299297 4.676070e-01 1.000000e+00        False
891	75   50 0.178436  0.032489 7.852231e-04 3.926115e-03         True
892	75  100 0.178436  0.198402 2.530410e-01 1.000000e+00        False
893	75  125 0.178436  0.137842 1.293482e-01 6.467408e-01        False
894	
895	==================== 32 markdown
[... 509 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; wc -w *.txt; grep -n -i -E "baseline|STTC|tiling|10 min|5 min|minute|layer|depth|control|Wilcoxon|Kruskal|sham|standard deviation|channel|Kilosort|trial" *.txt | cut -c1-400 | head -120
```

```
9329 10.1088-1741-2552-ac889f.txt
17:To be a capable therapeutic technique, it is highly desirable to modulate neuronal connectivity and network functioning. Abnormalities in the ways that neurons fire in relation to each other and behave as a circuit are often a marker of pathology. Epilepsy is characterized by unusual synchronized firing, resulting in abnormal high correlation between neurons ( Staba et al., 2002 ; Warren et al.
23:Here we present an investigation of tFUS’s neuromodulatory effect on neuronal firing and correlation in the somatosensory hind limb (S1HL) region of the rat brain in response to peripheral electrical stimulation at a unilateral limb. We present evidence that the delivery frequency of pulsed sonication, i.e., sonication repetition frequency (SRF), is important to the induced correlation changes,
29:Thirty adult male Wistar rats (weight range 400-600 g) were studied, according to a protocol approved by the Institutional Animal Care and Use Committee of Carnegie Mellon University. In each animal, craniotomy was performed to create a 2 mm burr hole allowing the electrode to target the S1HL region of the rat brain (ML: −3 mm, AP: −0.84 mm, depth: 1 mm) and neural recordings were taken with a 
33:Ultrasound was delivered in pulses using a single element focused transducer with a concave surface (AT31529, Blatek Industries, Inc., USA), with an outer diameter of 25.4 mm, fundamental frequency f 0 of 0.5 MHz, and a nominal focal distance of 38 mm. The transducer was attached to a collimator filled with ultrasound gel which was pointed towards the targeted brain region ( Figure 1A ). Ultras
37:A diagram illustrating the processing steps is shown in Figure 2C . For spike analysis, recordings were bandpass filtered between 300 Hz and 6 kHz. Spike sorting was performed using Kilosort 2.0 ( Pachitariu et al., 2016 ). Phy2, a manual spike sorting GUI was then used to check the output of Kilosort for errors, and merge or split any discovered clusters t
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '29,31p;35,47p;53,59p;107,128p' *.txt | fold -w 250 -s
```

```
Thirty adult male Wistar rats (weight range 400-600 g) were studied, according to a protocol approved by the Institutional Animal Care and Use Committee of Carnegie Mellon University. In each animal, craniotomy was performed to create a 2 mm burr 
hole allowing the electrode to target the S1HL region of the rat brain (ML: −3 mm, AP: −0.84 mm, depth: 1 mm) and neural recordings were taken with a 32-channel electrode inserted at a 30° degree incidence angle, tilted towards the posterior ( 
Figures 1A , 1B ). The electrode used was a 10 mm single shank electrode with two side columns of ten channels and twelve channels in the middle column, with electrodes arranged to be 50 microns away from each other vertically and horizontally 
(A1x32-Poly3-10mm-50-177, Neuronexus, Ann Arbor, MI, USA). A TENS (transcutaneous electrical nerve stimulator) unit electrical stimulation device was attached to the leg with conductive gel placed at the dual electrode contact points for peripheral 
stimulation (MLADDF30, ADInstruments Inc., Colorado Springs CO, USA). As this device did not interface with the recording system, needle EMG electrodes were inserted in the hind limb, and the artifact from the electrical stimulus onset was recorded 
and detected in order to co-register peripheral stimulation reference to the brain recordings. The ultrasound was also delivered at a 30° degree incidence angle to the anterior, from the opposite angle to the recording electrode, so that the 
recording was done from the area being targeted by the ultrasound with peak intensity, with profile shown in Figure 1C . Peripheral electrical stimulation was delivered with a duration of 65 μs in pulses at 0.2 Hz (every 5 seconds) with intensity 
ranging from 5-11 mA, decided based upon the minimum amount that elicited a visible leg twitch. The recorded electrical stimulation artifacts, found using threshold detection, were observed exactly 5 seconds apart during recordings, validating the 
trial alignment method
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/000173/versions/0.220927.0404/ > ds.json; python3 -c "
import json;d=json.load(open('ds.json'))
print(d.get('description'));print(d.get('assetsSummary'));print([k for k in d])
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000173/versions/0.220927.0404/assets/?page_size=400" > as.json; python3 - <<'E'
import json,subprocess,collections
a=json.load(open('as.json'))['results']
print(len(a))
ids=[x['asset_id'] for x in a]
vm=collections.Counter(); sd=collections.Counter()
for i in ids[:118]:
    m=json.loads(subprocess.run(['curl','-s',f'https://api.dandiarchive.org/api/dandisets/000173/versions/0.220927.0404/assets/{i}/'],capture_output=True,text=True).stdout)
    vm[str(m.get('variableMeasured'))]+=1
    for w in m.get('wasGeneratedBy',[]):
        sd[(w.get('name'),w.get('description'))]+=1
print(vm)
for k,v in sd.items(): print(v,k)
E
```

Result: the fetched text is not kept.

**Agent**

Archive metadata confirms only a units table in every asset. Now testing the STTC and elicited-spike helpers on synthetic data.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import numpy as np, tfus
rng=np.random.default_rng(0)
def ref_sttc(a,b,t0,t1,dt,res=1e-4):
    grid=np.arange(t0,t1,res)
    def T(x):
        m=np.zeros(len(grid),bool)
        for s in x: m|=(np.abs(grid-s)<=dt)
        return m.mean()
    def P(x,y): return np.mean([np.min(np.abs(y-s))<=dt for s in x])
    ta,tb=T(a),T(b);pa,pb=P(a,b),P(b,a)
    return 0.5*((pa-tb)/(1-pa*tb)+(pb-ta)/(1-pb*ta))
for k in range(4):
    a=np.sort(rng.uniform(0,20,rng.integers(5,60)));b=np.sort(np.r_[a[::2]+rng.normal(0,0.02,len(a[::2])),rng.uniform(0,20,20)])
    b=b[(b>=0)&(b<20)]
    print(round(tfus.sttc_matrix([a,b],0,20)[0,1],4), round(ref_sttc(a,b,0,20,0.05),4))
# single spike b
a=np.array([1.0,5.0]);b=np.array([5.02])
print(tfus.sttc_matrix([a,b],0,10)[0,1], ref_sttc(a,b,0,10,0.05))
# elicited vs psth baseline-subtract-and-sum
u=np.sort(rng.uniform(0,600,3000));st=np.arange(1,600,5.0)+0.003
for bw in (0.005,0.01,0.02):
    h=tfus.psth(u,st,bw);n=int(round(0.5/bw));print(len(h),(h[n:]-h[:n].mean()).sum(), tfus.elicited(u,st))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.venv* /opt 2>/dev/null; which -a python python3 uv pip 2>/dev/null; python3 -m pip --version 2>&1 | head -1
```

```
/opt:
actionarchivecache
az
containerd
google
hca
hostedtoolcache
microsoft
pipelinesagent-cache
pipx
pipx_bin
post-generation
primer
runner-cache
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for p in /usr/bin/python3; do $p -c "import numpy, scipy; print('ok')"; done; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy h5py requests remfile 2>&1 | tail -2
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy, scipy; print('ok')
    ^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'E'
import numpy as np, tfus
rng=np.random.default_rng(0)
def ref_sttc(a,b,t0,t1,dt,res=1e-4):
    grid=np.arange(t0,t1,res)
    def T(x):
        m=np.zeros(len(grid),bool)
        for s in x: m|=(np.abs(grid-s)<=dt)
        return m.mean()
    def P(x,y): return np.mean([np.min(np.abs(y-s))<=dt for s in x])
    ta,tb=T(a),T(b);pa,pb=P(a,b),P(b,a)
    return 0.5*((pa-tb)/(1-pa*tb)+(pb-ta)/(1-pb*ta))
for k in range(4):
    a=np.sort(rng.uniform(0,20,rng.integers(5,60)));b=np.sort(np.r_[a[::2]+rng.normal(0,0.02,len(a[::2])),rng.uniform(0,20,20)])
    b=b[(b>=0)&(b<20)]
    print(round(tfus.sttc_matrix([a,b],0,20)[0,1],4), round(ref_sttc(a,b,0,20,0.05),4))
a=np.array([0.01,5.0]);b=np.array([5.02, 9.99])
print(tfus.sttc_matrix([a,b],0,10)[0,1], ref_sttc(a,b,0,10,0.05))
u=np.sort(rng.uniform(0,600,3000));st=np.arange(1,600,5.0)+0.003
for bw in (0.005,0.01,0.02):
    h=tfus.psth(u,st,bw);n=int(round(0.5/bw));print(len(h),(h[n:]-h[:n].mean()).sum(), tfus.elicited(u,st))
# periodic stimulus recovery: synthetic population with response at 1.234 s phase
t=np.sort(np.r_[rng.uniform(0,1800,20000), (np.arange(0,1800,5.0)+1.234)[:,None]+rng.exponential(0.01,(360,10))].ravel() if False else np.r_[rng.uniform(0,1800,20000), ((np.arange(0,1800,5.0)+1.234)[:,None]+0.008+rng.exponential(0.01,(360,10))).ravel()])
times,info=tfus.stimulus_times(t,0,1800); print(times[:2], info)
E
```

```
0.5683 0.5683
0.4987 0.4987
0.5294 0.5294
0.4963 0.4963
0.4879032258064517 0.4878956042741066
200 0.39166666666666733 0.39166666666666666
100 0.391666666666667 0.39166666666666666
50 0.3916666666666662 0.39166666666666666
[1.233   6.23301] {'period': np.float64(5.000009999999992), 'z': np.float64(20.294571508666643), 'onset': np.float64(1.233)}
```

**Agent calls Bash**

```bash
cd paper; grep -n -o -E ".{300}(90%|0\.99|large correlation changes|least average).{300}" *.txt | fold -w 250 -s
```

```
65:riation in response, but there are clearly more and larger decreases in the sham condition. Although the control condition without active ultrasound delivered has an average closer to 0 than that in the sham condition, the difference between the 
two conditions is not statistically significant ( p = 0.99), which indicates that the off-target effect observed from the sham condition is considered minimal. As the true ultrasound conditions were found to be significantly different from the 
control condition as well as the sham condition, we consider this to be strong evidence that tFUS is genuinely cap
69: ( Figures 4F – H ) it appears that there are specific neurons which have strong correlation changes with a large number of neurons. This is visualized as the crosses in the heatmap figures, which show that some neurons had strong changes in the 
correlations (change in STTC metric > 0.1) with about 90% of other neurons. We hypothesize that these represent the neurons which ultrasound stimulation succeeded in stimulating in a manner causing synaptic plasticity changes, and that more minor 
correlation changes in other neurons may be resulting from downstream impacts of these bigger correlation chan
```

**Agent**

**A. Outcomes** (23 claims in the claims file)

| claim id | outcome | reason |
|---|---|---|
| fig3a-psth-shape | not_reproduced | At 5, 10 and 20 ms bins the baseline-subtracted average never drops to or below baseline within 0.5 s (cell 21: at 10 ms the minimum is 0.005 after a 0.15 peak, then about 0.01 to 0.024 up to 0.5 s). So there is no quiet period and no return to baseline as the criterion defines them. 39.5% of units have the shape at 10 ms. |
| fig3b-ultrasound-increase-vs-sham | reproduced | Main analysis (cell 25): all five SRF means are above 0 and above sham (−0.092), with corrected p < 0.05 under both B1 and B2. Only 100 Hz has p < 1e-13. |
| fig3b-sham-no-increase | reproduced | Sham mean is −0.092 and median −0.058. Outliers with a decrease come from 3 sessions under O1 and 4 under O2 (cell 27). F1 flags 54% of sham units as changed, F2 flags 1.8%. |
| fig3b-10hz-highest | not_reproduced | 10 Hz has the highest mean (0.299), but 10 vs 75 Hz has p = 0.47 uncorrected. 10 vs 125 Hz has corrected p = 0.52 (B1) and 0.049 (B2) (cell 29). Neither branch of the criterion holds. |
| fig3b-75hz-least | not_reproduced | The lowest SRF mean is 50 Hz (0.032), not 75 Hz (0.178). 75 Hz differs from 50 Hz and not from 10 Hz (cell 31). In the all-sessions variant 75 Hz is not lowest either (cell 19). |
| fig3b-control | blocked (data_missing) | No session is labelled control (cell 10). Archive metadata gives `variableMeasured` = Units for all 118 assets and no control label. |
| control-vs-sham-firing | blocked (data_missing) | Same reason. |
| fig3c-increase-duration | reproduced | Median duration over sessions with an elevated first bin is 10 min (E1, 22 sessions) or 20 min (E2, 29). Both fall within 9 to 22 min, and 10 (E1) or 15 (E2) sessions stay elevated to the end (cell 33). Under E2, sham also has an elevated first bin in 9/22 sessions (median 25 min), so E2 is not specific. |
| fig4a-correlation-vs-sham | not_reproduced | In the main analysis 10 Hz differs from sham (corrected p 0.043 under B1, 0.010 under B2) and 75 Hz does not (p = 0.55) (cell 37). This misses both the full and the partial criterion. |
| fig4a-control-only-100hz | blocked (data_missing) | No control sessions. |
| fig4a-100hz-highest | partially_reproduced | 100 Hz has a higher mean and median than every testable group and differs from 4 of 5 (not 125 Hz: corrected p 0.87 under B1, 0.25 under B2). Control cannot be tested (cell 39). |
| fig4a-50hz-lowest | partially_reproduced | 50 Hz is lower than, and differs from, sham, 75, 100 and 125 Hz, and does not differ from 10 Hz (cell 41). That is 4 of the 5 required; control cannot be tested. |
| fig4a-direction-by-srf | reproduced | The signs of the pooled means are as stated for all 5 SRFs (cell 43). The effects are tiny (10 Hz median −0.002, 75 Hz median 0.0008), and per-session means have the stated sign in only 3/8, 3/8 and 3/6 sessions at 10, 50 and 75 Hz. |
| fig4b-significant-change-ratio | reproduced | Under P1, all six S readings give 5 of 5 SRFs with the stated majority (cell 45). 10 Hz under S1_10 is marginal (0.491). |
| fig4-mixed-changes | partially_reproduced | All six testable conditions hold under reading (b), S1_5 and S2_5 (cell 47). Control is missing, so 6 of 7 conditions are tested. |
| fig4ce-correlation-duration | reproduced | Reading (b), S1_10, 5-min bins, E1: fraction lasting to the end 0.508, median of the others 10 min (cell 49). Only 6 of 48 combinations meet the full criterion. Under reading (a), the 50 Hz sessions, none reach even the partial range (0.67 to 0.87). |
| fig4fh-few-neurons-drive-changes | reproduced | Under S3 there are hub sessions with more than half of the significant pairs at 100 Hz (4) and at 50 Hz (1) (cell 51). If "in those sessions" means every hub session, it fails: two of three 50 Hz hub sessions are at 0.44 and 0.36. Sham also has hubs (3/22). |
| correlation-75hz-least | partially_reproduced | 75 Hz has the least correlation change under both (a) and (b), but the lowest firing change is 50 Hz (cell 53). |
| large-correlation-change-with-firing-change | reproduced | Holds under F1 for all six S readings, e.g. 0.557 vs 0.454 for S1_10 (cell 55). It fails under F2. F1 is an assumption (claims file), and it flags 54% of sham units, so the threshold is loose and the margin over 0.5 is thin. |
| fig5-condition-levels-kept | blocked (data_missing) | There is no electrodes table and the units table has only id and spike_times (cell 4, all 118 files). Archive asset metadata lists only Units. |
| fig5b-100hz-l3-above-l5 | blocked (data_missing) | Same reason. |
| fig5c-50hz-no-layer-difference | blocked (data_missing) | Same reason. Note that the variance part (L4 largest) also needs depth. |
| fig5d-sham-l5-not-significant | blocked (data_missing) | Same reason. |

Blocked claims, checked against the archive: the API metadata for the dandiset and for each of the 118 assets lists `variableMeasured` = Units only. Every asset has the same `wasGeneratedBy` ("Rat SEP induction"), with no condition or control label. The dandiset description mentions only true and sham conditions. No part of the layer claims can be tested. For the control claims, several files have 10 to 33 min of unaccounted recording before the shared sham part (BH243_100sham, BH270_75sham, BH275_75sham; cell 12). These segments are too short to be whole control sessions and are unlabelled, so blocked stands. The notebook does not discuss these segments.

**B. Problems**

1. [affects a conclusion] Cell 16 and `analyse_session`, session selection. Excluding sessions with fewer than 120 trials or less than 10 min on a side is the author's choice. For fig4a-correlation-vs-sham it decides the outcome: the all-sessions variant (cell 19, B1) gives 10 Hz not different from sham (corrected p 0.11) and 50, 75, 100 and 125 Hz all different, which would be reproduced. The main analysis gives not_reproduced. I judge the main analysis the faithful one, because the paper fixes 120-trial windows and the variant is contaminated (item 2). The 10 Hz result rests on 549 pairs from 8 sessions at corrected p = 0.043, so it is fragile.
2. [does not affect a conclusion] `analyse_session`: `sttc_before` and `sttc_after` always use offset ± 600 s, not clipped to the session's blocks. In the all-sessions variant (cell 19), STTC windows therefore cross into the neighbouring block or the other session, e.g. BH253_100sham sham with a 3.9 min pre-block and BH248 with a 4.6 min post-block. The variant is not a clean sensitivity check.
3. [affects a conclusion] Cells 12, 14 and 16: there is no quality gate on stimulus-time recovery. Some kept sessions show no locking: BH272_75sham us (response 0.80 vs shifted 3.48) and BH301_100sham us (19.8 vs 21.7). Others show a doubtful join: BH243_100sham us (pre-phase 4.7 < post-phase 5.6) and BH270_75sham sham (39.3 < 55.8). Their elicited-spike values are noise. With 75 Hz at 6 sessions, this can move the group means the firing claims rank (fig3b-75hz-least, fig3b-10hz-highest, correlation-75hz-least). Whether it flips an outcome is unchecked.
4. [does not affect a conclusion] `stimulus_times` places the stimulus at the response onset minus 5 ms, separately for the pre and post blocks. Any latency change after ultrasound is absorbed. The 0.5 s windows make this minor. Synthetic test: the onset was recovered within 1 ms.
5. [does not affect a conclusion] `significant` and `_bins`: spurious joins truncate pre-blocks (e.g. BH250_100sham, joins at 6.6 and 19.6 min). That leaves one 10-min baseline bin, so the SD is NaN and the pair is silently non-significant under S1_10 and S2_10. The number of sessions affected is not reported.
6. [does not affect a conclusion] Cell 33 `durations`: `post[np.isfinite(post)]` drops NaN bins wherever they fall, which shifts later bins earlier in time. Cell 49 does the same.
7. [does not affect a conclusion] Data versus paper: kept sessions are 8/8/6/12/7 at 10/50/75/100/125 Hz and 22 sham, against the paper's 10/15/10/15/10 and 30 sham. BH249 has three ultrasound files where the paper describes two per animal. Pooling pairs over sessions as independent observations inflates p-values. It follows the paper, but it means the p-value thresholds (1e-13, 1e-7) are not comparable.
8. [does not affect a conclusion] Helpers I tested on synthetic inputs give correct results. `sttc_matrix` matches a brute-force STTC to 4 decimals, including at the window edges. `elicited` equals the PSTH baseline-subtract-and-sum at 5, 10 and 20 ms bins. Bonferroni ×21 with only 6 groups is conservative, as the claims file specifies.
9. I found no place where the claims file misreads the paper. One weakness: the fig3b-sham O1 rule (below the 1st percentile) always yields about 1% of units, so the outlier test is close to automatic.

**C. Not checked, and the output that would have let me**

- Whether the join is the true ultrasound boundary in each kept session. A per-session plot or table of the phase track around the join, with a pass/fail flag, would show this.
- Whether the firing outcomes survive dropping poorly locked sessions. Cell 23/29/31 rerun excluding sessions with response ≤ 1.5× shifted, or with pre_at_pre < pre_at_post, would answer it.
- Robustness of fig4a 10 Hz vs sham. A session-level test (one mean per session) and a leave-one-session-out p for 10 Hz would show it.
- fig3a: the minimum of the average PSTH relative to the baseline SD, and the PSTH per session. This would show whether the missing "quiet period" is a mixing effect or a property of the data.
- fig4fh: the S3 hub table lists every hub session, but the criterion's "in those sessions" needs one stated reading. A count of all hub sessions per condition with share > 0.5 would settle it.
- fig3c and fig4ce: per-session durations with session IDs and post-block lengths, to see how "to the end" depends on truncated blocks.

## End of run

17 turns, 4 minutes, $1.68 at API prices, result: success.
