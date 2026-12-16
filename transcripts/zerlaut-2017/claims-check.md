# zerlaut-2017 · claims-check · run 49732747996

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/; cat claims/zerlaut-2017.yaml; grep -n "Reader" -A40 docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/zerlaut-2017.yaml"
}
```

```
1	# Claims for Zerlaut and Destexhe (2017), PLoS Computational Biology, doi:10.1371/journal.pcbi.1005452,
2	# on EBRAINS BPTS-CRR ("Input Impedance Recordings in Neocortical Pyramidal cells").
3	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-16, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC5409182, JATS
7	# flattened to paper/10.1371-journal.pcbi.1005452.txt), with Results, Table 1, figure legends,
8	# Discussion, Methods and the legends of S1 to S5 Figs; and the supplement S1 Text (the
9	# mathematical derivation, pcbi.1005452.s001.pdf, extracted into the same .txt file). No PDF of
10	# the main article was supplied, so the correlation coefficients and p-values printed inside the
11	# Fig 6 panels ("see values in Fig 6A") could not be read; the claims on Fig 6 rest on the
12	# sentences of the Results and carry no expected values for them. The S1 to S5 Figs are images;
13	# only their legends were read.
14	#
15	# Code read: the Data Availability statement links
16	# https://bitbucket.org/yzerlaut/diverse_coupling_to_synaptic_activity, which now answers HTTP
17	# 410 (gone). The repository of the same name on the first author's GitHub,
18	# https://github.com/yzerlaut/diverse_coupling_to_synaptic_activity, was read at commit
19	# e98d61f5913caf284a2de0c1911b8b02b621282f (2019-08-23; the commit before, 8223e95, is dated
20	# 2017-04-05, the time of publication). It holds the analytical model (theory/), the NEURON
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Reader" -A60 docs/protocol.md | head -150; python tools/claims_check.py claims/zerlaut-2017.yaml paper/10.1371-journal.pcbi.1005452.txt; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 103,200p docs/protocol.md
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
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "abstract\|^Results\|^Methods\|^Discussion\|Table 1\|Fig 2\|order of magnitude\|0.7\|100Hz\|3953\|0.18\|four\|log-normal\|normal\|30/30\|c<0.4\|speed\|S3 Fig\|S4 Fig\|S5 Fig\|387\|1.05" paper/10.1371-journal.pcbi.1005452.txt | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" paper/10.1371-journal.pcbi.1005452.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005452.txt",
 "offset": 9,
 "limit": 50
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005452.txt",
 "offset": 200,
 "limit": 340
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005452.txt",
 "offset": 58,
 "limit": 240
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005452.txt",
 "offset": 298,
 "limit": 64
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005452.txt",
 "offset": 437,
 "limit": 96
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 60 git clone -q https://github.com/yzerlaut/diverse_coupling_to_synaptic_activity.git repo 2>&1 | tail -2; cd repo 2>/dev/null && git log -1 --format=%H && grep -n "1e-\|INDEXES\|pearson\|log" coupling_model/nice_plot.py | head -40
```

```
e98d61f5913caf284a2de0c1911b8b02b621282f
4:from scipy.stats.stats import pearsonr
23:INDEXES, MARKER, SIZE = [0, 2, 27, 1], ['^', 'd', '*', 's'], [12, 11, 17, 10]
24:NU0s, NUs, UNBALANCEDs, PROXs, DISTs, SYNCHs = NU0[INDEXES], NU[INDEXES], UNBALANCED[INDEXES], PROX[INDEXES], DIST[INDEXES], SYNCH[INDEXES]
25:VTHREs, DMUVs, DTSVs, DTVs = VTHRE[INDEXES], DMUV[INDEXES], DTSV[INDEXES], DTV[INDEXES]
29:# cond = (NU0>1e-3) & (NU0<8)
31:cond = (NU0>1e-4)
59:y = np.log(NU)/np.log(10)
60:ys = np.log(NUs)/np.log(10)
61:yy = np.log(COUPLINGS[0,:][(1e-2<COUPLINGS[0,:]) & (COUPLINGS[0,:]<1e3)])/np.log(10)
70:cc, pp = pearsonr(VTHRE, y)
80:    cc, pp = pearsonr(X, y)
93:y = np.log(UNBALANCED)/np.log(10)
94:ys = np.log(UNBALANCEDs)/np.log(10)
103:cc, pp = pearsonr(VTHRE, y)
112:    cc, pp = pearsonr(X, y)
125:y = (PROX-NU0) #np.log(PROX+NU)/np.log(10)
126:ys = (PROXs-NU0s) #np.log(PROXs+NUs)/np.log(10)
133:y = 100.*(PROX-NU0)/NU #np.log(PROX+NU)/np.log(10)
134:ys = 100.*(PROXs-NU0s)/NUs #np.log(PROXs+NUs)/np.log(10)
[... 11 more lines not kept]
```

**Agent**

Checker passes (17 claims, 0 problems). I'm now checking the criteria against the paper's code, which I could clone.

**Agent calls Bash**

```bash
cd $TMPDIR/repo && sed -n 1,60p coupling_model/nice_plot.py; grep -n "def single_experiment\|def \|mean()\|-54\|-55\|muV0\|coupling\[" coupling_model/simple_coupling.py | head -40
```

```
import numpy as np
import sys
sys.path.append('../')
from scipy.stats.stats import pearsonr
import matplotlib.pylab as plt
sys.path.append('../code')
from my_graph import set_plot, put_list_of_figs_to_svg_fig

import matplotlib
font = {'size':24}
matplotlib.rc('font', **font)

COUPLINGS, BIOPHYSICS = np.load('data/elctrophy_vs_coupling.npy')
E_LABELS = [r"$\langle V_\mathrm{thre}^\mathrm{eff} \rangle_\mathcal{D}$ (mV)",\
            r"$\langle \partial \nu / \partial \mu_V \rangle_\mathcal{D}$ (Hz/mV)",\
            r"$\langle \partial \nu / \partial \sigma_V \rangle_\mathcal{D}$ (Hz/mV)",\
            r"$\langle \partial \nu / \partial \tau_V^{N} \rangle_\mathcal{D}$ (Hz/%)"]

VTHRE, DMUV, DTSV, DTV = [BIOPHYSICS[i,:] for i in range(BIOPHYSICS.shape[0])]
NU0, NU, UNBALANCED, PROX, DIST, SYNCH = [COUPLINGS[i,:] for i in range(COUPLINGS.shape[0])]
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo && sed -n 1,60p coupling_model/simple_coupling.py; sed -n 120,150p coupling_model/nice_plot.py
```

```
import numpy as np
import sys
sys.path.append('../')
from theory.analytical_calculus import get_the_fluct_prop_at_soma
from simple_synaptic_integration import get_fluct_var
from firing_response_description.template_and_fitting import final_func
from scipy.stats.stats import pearsonr

## LOADING ALL CELLS PROPERTIES
soma, stick, params = np.load('../input_impedance_calibration/mean_model.npy')
ALL_CELLS = np.load('../input_impedance_calibration/all_cell_params.npy')

def single_experiment(i_nrn, balance=-54e-3):
    
    ## FIRING RATE RESPONSE for control
    feG, fiG, feI, fiI, synch, muV, sV, TvN, muGn = get_fluct_var(i_nrn, balance=balance)
    Fout0 = final_func(ALL_CELLS[i_nrn]['P'], muV, sV, TvN,\
                      ALL_CELLS[i_nrn]['Gl'] , ALL_CELLS[i_nrn]['Cm'])

    fig, ax = plt.subplots(figsize=(4,3))
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/input_impedance_calibration && grep -n "450\|logspace\|\[:3\]\|mean(\|pi/2\|def \|Nelder\|400e6\|50e-12\|linspace\|\*3\|3\*" plot_data.py minimization.py get_calib.py | head -60
```

```
plot_data.py:8:def make_experimental_fig():
plot_data.py:15:    HIGH_BOUND = 450 # higher nound for frequency
plot_data.py:22:            MICE.append({'freq':freq[np.argsort(freq)], 'psd':psd[np.argsort(freq)], 'phase':(phase[np.argsort(freq)]%(2.*np.pi)+np.pi/2.)%(2.*np.pi)-np.pi/2.})
plot_data.py:36:    X = 300+np.arange(3)*300
plot_data.py:39:        rm = m['psd'][:3].mean()
plot_data.py:58:                   xticks=[1,10,100,1000], yticks=[0,np.pi/4.,np.pi/2.],\
plot_data.py:59:                   yticks_labels=[0,'$\pi/4$', '$\pi/2$'],
minimization.py:18:f_bins = np.logspace(np.log(.1)/np.log(10), np.log(all_freq.max())/np.log(10), 20)
minimization.py:20:psd_means = np.array([all_psd[digitized == i].mean() for i in range(1, len(f_bins))])
minimization.py:22:phase_means = np.array([all_phase[digitized == i].mean() for i in range(1, len(f_bins))])
minimization.py:33:L_soma = np.linspace(5., 20., N)*1e-6
minimization.py:34:L_dend = np.linspace(300., 800., N)*1e-6
minimization.py:35:D_dend = np.linspace(.5, 4., N)*1e-6
minimization.py:36:G_PAS = np.linspace(1e-5, 1e-4, N)*1e4
minimization.py:37:CM = np.linspace(.8, 1.8, N)*1e-2
minimization.py:38:RA = np.linspace(10., 90., N)*1e-2
minimization.py:44:def get_input_imped(soma, stick, params):
minimization.py:48:    psd, phase = np.abs(output)/1e6, (np.angle(output)+np.pi/2.)%(2.*np.pi)-np.pi/2.
minimization.py:52:def compute_deviations(factor_for_phase=3.):
minimization.py:65:def find_minimum():
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/input_impedance_calibration && sed -n 168,185p get_calib.py; sed -n 128,150p minimization.py
```

```
### MEAN MODEL
    psd, phase = get_input_imped(soma, stick, params)
    AX[1,0].loglog(f, psd, 'k-', alpha=.8, lw=4)
    AX[1,1].semilogx(f[:-1], -phase[:-1], 'k-', alpha=.8, lw=4, label='medium size \n   model')

    
    ### MODEL VARIATIONS
    base = np.linspace(0,1,4)
    for Rrm, b in zip([250, 350, 600, 800], base):
        soma1, stick1, params1 = adjust_model_prop(Rrm, soma, stick)
        psd, phase = get_input_imped(soma1, stick1, params1)
        AX[1,0].loglog(f, psd, '-', color=mymap(b,1), ms=5)
        AX[1,1].semilogx(f[:-1], -phase[:-1], '-', color=mymap(b,1), ms=5)

    ### ===================== FINAL graph settings


    ax3 = fig.add_axes([0.19,0.125,0.015,0.18])
def single_comp_imped(f, Rm, Cm):
    imped = Rm/(1.+1j*2.*np.pi*f*Rm*Cm)
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo && grep -n "def \|exp_type\|synchrony\|linspace" coupling_model/simple_synaptic_integration.py | head -30; ls numerical_simulations active_ball_and_rall_tree 2>&1 | head
```

```
9:def find_inh_cond_for_balance(feG, fiG, feI, fiI, fe0, i_nrn, balance, precision=1e2):
16:def get_fluct_var(i_nrn, F=None, exp_type='non specific activity',\
20:        F = np.linspace(0., .4, len_f)
22:    synch = 0.05+0*F # baseline synchrony
31:    if exp_type=='non specific activity':
34:    elif exp_type=='unbalanced activity':
37:                                             balance+3e-3*np.linspace(0,1,len(F)), precision=precision)
38:    elif exp_type=='proximal activity':
41:    elif exp_type=='distal activity':
44:    elif exp_type=='synchrony':
45:        synch = synch+np.linspace(0., 0.63, len(F))
50:        print('problem with the protocol: ', exp_type)
54:                  'fe_dist':feI+fe0,'fi_dist':fiI, 'synchrony':synch+0.*F}
62:def sine(t, w, t0=0):
71:           'synchrony']
89:    #              'synchrony', 'non specific activity']
91:                 'synchrony']
94:    F = np.linspace(0,1, len_f)
106:                   get_fluct_var(i_nrn, exp_type=PROTOCOLS[i], len_f=len_f, precision=precision)
128:                                          exp_type=PROTOCOLS[i], len_f=len_f, precision=precision)
[... 11 more lines not kept]
```

**Agent**

Code details the criteria cite check out. Now making the edits.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "  criterion: Each cell's input resistance as the mean of its three lowest-frequency moduli\n    (plot_data.py). Reproduced when the ratio of the largest to the smallest is between 5 and 11\n    (one order of magnitude, approached from below, widened by 10% above); the lower bound 5 is\n    a reading of \"almost\", as the paper gives no number. The ratio is reported.",
 "new_string": "  criterion: Each cell's input resistance as the mean of its three lowest-frequency moduli\n    (plot_data.py). Reproduced when the ratio of the largest to the smallest is between 5 and 11\n    (one order of magnitude, approached from below, widened by 10% above); the lower bound 5 is\n    a reading of \"almost\", as the paper gives no number. The ratio is reported.\n- id: fig2c-input-resistance-range-firing-dataset\n  statement: The input resistance of the 30 cells of the firing response dataset almost spans\n    one order of magnitude.\n  source: Results, Estimating the passive properties, paragraph 4; Figure 2C, bottom\n  quote: their input resistance almost spans one order of magnitude (both in the present n = 13\n    cells, see the low frequency modulus values in Fig 2A , as well as in the firing response\n    dataset, see bottom in Fig 2C )\n  data: elsewhere\n  where: GitHub yzerlaut/diverse_coupling_to_synaptic_activity at commit e98d61f5913caf284a2de0c1911b8b02b621282f\n    (data_firing_response/cell1.npz to cell30.npz, input resistance as 1/Gl)\n  criterion: Each cell's input resistance from its firing response file, as in\n    fig2c-synapse-number. Reproduced when the ratio of the largest to the smallest is between 5\n    and 11, read as in fig2a-input-resistance-range. The ratio is reported."
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "    are. The grid of the Methods (B from 2 to 7) is run as a variant.",
 "new_string": "    are. The Methods print B in 2 to 7 with five points per dimension, which no integer grid\n    satisfies; the code's B from 2 to 6 is one reading and B from 2 to 7 (six values) the\n    other, and the claim is reproduced under either."
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "  criterion: For each of the 13 cells, the model resized to its input resistance with\n    adjust_model_prop (get_calib.py). In each bin with a centre above 20 Hz and below 450 Hz,\n    the SD over cells of the data phase and of the model phase. Reproduced when the data SD\n    exceeds the model SD in every such bin, partially when in most. \"Strongly\" has no number in\n    the paper; the ratio of the SDs is reported.",
 "new_string": "  criterion: The paper compares the spread of the phases in Fig 2A with that of the resized\n    models in Fig 2B and names no measure; the measure is open, with two readings. (a) For each\n    of the 13 cells, the model resized to its input resistance with adjust_model_prop\n    (get_calib.py); in each bin with a centre above 20 Hz and below 450 Hz, the SD over cells of\n    the data phase and of the model phase. (b) As the Fig 2B code, the models resized to 250,\n    350, 600 and 800 MOhm; in the same bins, the range (largest minus smallest) of the data\n    phase over the 13 cells and of the model phase over the four models. Reproduced when the\n    data spread exceeds the model spread in every such bin under one reading, partially when in\n    most. \"Strongly\" has no number in the paper; the ratio of the spreads is reported."
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now Fig 3, 4, 5, 6 and S5 criteria.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "  - quantity: synchrony correction\n    value: 0.18\n    tolerance: 0.018",
 "new_string": "  - quantity: synchrony correction\n    value: 0.18\n    tolerance: 0.018\n  criterion: On the medium-size model, each of the five variables varied around the baseline\n    configuration with the others fixed (Fig 3B legend). The shift is the mean of numerical\n    minus analytical sigma_V over the scans; the correction is the synchrony increment that\n    brings the analytical sigma_V onto the numerical one, found with a Newton method (Fig 3B\n    legend). The trends are kept when mu_V, sigma_V and tau_V change in the same direction in\n    both over each scan. Reproduced when both values are within tolerance and the trends are\n    kept."
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "  - quantity: depolarisation over the unbalanced range\n    value: 3\n    tolerance: 0.3\n    unit: mV",
 "new_string": "  - quantity: depolarisation over the unbalanced range\n    value: 3\n    tolerance: 0.3\n    unit: mV\n  criterion: The four protocols as defined in the Results (unbalanced, excitation from 0.05 to\n    0.5 Hz and balance moved linearly from -55 to -52 mV; proximal excitation to 1.7 Hz; distal\n    excitation to 0.7 Hz; synchrony increased with rates fixed) and in\n    coupling_model/simple_synaptic_integration.py get_fluct_var, on the medium-size model.\n    Expected values within tolerance (10% of the reported values). Qualitative parts, sigma_V\n    monotonic for unbalanced and distal activity and with an interior maximum for proximal\n    activity; for synchrony, conductance ratio, mu_V and tau_V constant and sigma_V near linear.\n    \"Barely changes\" and \"near linear\" have no number in the paper; the standard choices used\n    are a distal rise in conductance ratio below a tenth of the proximal rise, and an R2 of 0.95\n    or more for a linear fit of sigma_V against synchrony. Reproduced when all parts hold."
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "    Reproduced when cell 1's baseline is below 0.1 Hz and those of cells 2 and 3 above 1 Hz,",
 "new_string": "    Reproduced when cell 1's baseline is below 0.1 Hz (a reading of \"about 1e-2 Hz\" as within\n    an order of magnitude; the paper gives no bound) and those of cells 2 and 3 above 1 Hz,"
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "  criterion: Cells with baseline above 1e-4 Hz (nice_plot.py; the Methods remove 3 of 30).\n    Pearson correlation of log10 baseline response with each of the four firing response\n    measures. The Fig 6A values are not in the text; the paper's own bound for no strong impact\n    (c < 0.4 and p > 0.01, Results paragraph 4) is used for both sides. Reproduced when the\n    excitability correlation has |c| of 0.4 or more with p below 0.01, the three others do not,\n    and log10 baseline spans 2 to 3.3 decades (range widened by 10%).",
 "new_string": "  criterion: The Methods remove the 3 of 30 cells of too low excitability, and the S3 Fig legend\n    describes them as having responses below 1e-3 Hz; nice_plot.py keeps cells with baseline\n    (the first point of the baseline response) above 1e-4 Hz, with the 1e-3 Hz cut commented\n    out. Readings, (a) baseline above 1e-3 Hz (legend), (b) above 1e-4 Hz (code); the number\n    removed under each is reported against the Methods' 3. Pearson correlation of log10\n    baseline response (nice_plot.py uses the mean of the baseline response) with each of the\n    four firing response measures. The Fig 6A values are not in the text; the paper's own bound\n    for no strong impact (c < 0.4 and p > 0.01, Results paragraph 4) is used for the absent\n    correlations, and its complement (|c| of 0.4 or more with p below 0.01) as the reading of\n    \"very strong\". Reproduced when the excitability correlation reaches that level, each of the\n    three others has c < 0.4 and p > 0.01, and log10 baseline spans 1.8 to 3.3 decades (2 to 3,\n    each bound widened by 10%)."
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "    nine sensitivity pairs. Reproduced when all 30 increase, excitability has |c| of 0.4 or more\n    with p below 0.01 for all three protocols, and none of the nine sensitivity pairs breaks the\n    bound.",
 "new_string": "    nine sensitivity pairs. Reproduced when all 30 increase, the log10 response of each\n    protocol spans 1.8 to 2.2 decades over the kept cells (two orders of magnitude, 10%),\n    excitability has |c| of 0.4 or more with p below 0.01 for all three protocols, and none of\n    the nine sensitivity pairs breaks the bound."
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "    |c| of 0.4 or more with p below 0.01, and excitability does not (c < 0.4 or p > 0.01, the\n    paper's bound).",
 "new_string": "    |c| of 0.4 or more with p below 0.01, and excitability does not (c < 0.4 and p > 0.01, the\n    paper's bound in Results paragraph 4, as written)."
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/zerlaut-2017.yaml",
 "old_string": "    (active_ball_and_rall_tree/, numerical_simulations/); a model result with no recorded data\n- id: discussion",
 "new_string": "    (active_ball_and_rall_tree/, numerical_simulations/); a model result with no recorded data\n  criterion: The NEURON simulations of S4 and S5 Figs, passive against NMDA and Ca2+ currents\n    (Larkum et al. mechanisms, numerical_simulations/), for each protocol. Following the S5 Fig\n    legend, qualitative means the direction of change of mu_V, sigma_V and tau_V with each\n    protocol, and of the spiking probability with a Hodgkin-Huxley soma. Reproduced when the\n    directions agree for all protocols except unbalanced excitation and synchrony of 0.4 or\n    more.\n- id: discussion"
}
```

```
The file claims/zerlaut-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat >> claims/zerlaut-2017.yaml <<'EOF'
checks:
- date: 2026-12-16
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Added fig2c-input-resistance-range-firing-dataset; the sentence of fig2a-input-resistance-range also states the range for the firing response dataset (Fig 2C, bottom), and no claim covered it.
  - table1-mean-model-fit, the Methods grid B in 2 to 7 with five points cannot be built on integers, so the code's 2 to 6 and the six values 2 to 7 are both readings and the claim is reproduced under either (protocol, readings rule); before, the Methods grid was only a variant.
  - fig2b-phase-variation-underestimated, the SD comparison per cell was not from the paper; it is now named as one reading, with the range over the four model sizes of the Fig 2B code (get_calib.py, 250 to 800 MOhm) as the other.
  - fig3-analytical-vs-numerical, added a criterion from the Fig 3B legend (one variable varied at a time, Newton method for the synchrony correction) for the trend part, which the expected values do not settle.
  - fig4-fluctuations-per-protocol, added a criterion with the protocol ranges of the Results and the qualitative parts; the bounds for "barely changes" and "near linear" are named as standard choices.
  - fig5-example-cells, the 0.1 Hz bound for a baseline "about 1e-2 Hz" is now named as a reading.
  - fig6a-baseline-excitability, the cell selection now follows the S3 Fig legend (responses below 1e-3 Hz removed) with the code's 1e-4 Hz (nice_plot.py, where the 1e-3 cut is commented out) as the other reading; the range of 2 to 3 decades is widened by 10% at both bounds (1.8 to 3.3, protocol), not only the upper; absence for the three sensitivities is judged on the paper's bound c < 0.4 and p > 0.01, where before any failure to reach the strong level counted.
  - fig6bde-excitability-controls-response, added the stated span of two orders of magnitude (1.8 to 2.2 decades) to the criterion; the statement claimed it and nothing tested it.
  - fig6c-proximal-speed-sensitivity, absence of the excitability correlation is judged on the paper's bound as written (c < 0.4 and p > 0.01); the file had "or".
  - s5-active-dendrites, added a criterion from the S5 Fig legend (directions of change of mu_V, sigma_V, tau_V and spiking probability, outside unbalanced excitation and synchrony of 0.4 or more).
  - Code claims checked against the repository at commit e98d61f (nice_plot.py indices and selection, simple_coupling.py coupling definitions and -54 mV default, plot_data.py and minimization.py bins, grid and single-compartment fit, get_calib.py model sizes); they hold.
  - Open, the Fig 6 correlation values and p-values are printed only in the figure, not supplied as a PDF; the strong-correlation level (|c| of 0.4 or more, p below 0.01) is a reading built as the complement of the paper's absence bound.
  - Open, the lower bound 5 for "almost spans one order of magnitude" (fig2a and fig2c range claims) and the 50 to 200 Hz window for "around 100Hz" are readings with no number in the paper.
  - Open, the leak conductance unit (325 against 32.5 uS/cm2) and the method of the time constant in Methods remain as the opening comment names them.
EOF
python tools/claims_check.py claims/zerlaut-2017.yaml paper/10.1371-journal.pcbi.1005452.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker's result line after my edits: `claims/zerlaut-2017.yaml: 18 claims, 18 quotes, 1 statistical values, 0 problems`. Before the edits it was 17 claims with 0 problems.

I went through the statements, sources, quotes and statistics against the paper. I also cloned the paper's code at commit e98d61f, the commit the file cites, to check what the criteria say about it. Those code details are correct: the example-cell indices and the 1e-4 Hz cell cut in `nice_plot.py`, how the responses are defined and the -54 mV default in `simple_coupling.py`, the bins and grid in `minimization.py`, and the four model sizes in `get_calib.py`.

**Changes, by claim**
- **New claim, `fig2c-input-resistance-range-firing-dataset`:** the paper's sentence also says the 30 cells of the firing response dataset span almost one order of magnitude in input resistance (Fig 2C). No claim covered that. These data are in the code repository, not the dataset.
- **`table1-mean-model-fit`:** the Methods ask for branch numbers 2 to 7 in five grid points, which can't be done with whole numbers. Both the code's 2 to 6 and all six values 2 to 7 are now readings, and either one counts.
- **`fig2b-phase-variation-underestimated`:** the comparison of spreads per cell came from the previous writer, not the paper. It is now one of two readings. The other compares ranges over the four model sizes the Fig 2B code uses.
- **`fig3-analytical-vs-numerical`, `fig4-fluctuations-per-protocol`, `s5-active-dendrites`:** these had qualitative parts that nothing tested. I added criteria taken from the figure legends and the Results. For "barely changes" and "near linear" in Fig 4 the paper gives no number, so the bounds I used are labelled as standard choices.
- **`fig5-example-cells`:** the 0.1 Hz bound for a baseline of "about 1e-2 Hz" is now labelled as a reading.
- **`fig6a-baseline-excitability`:**
  - Which cells are dropped now follows the S3 Fig legend (below 1e-3 Hz). The code's 1e-4 Hz cut is the second reading; in the code, the 1e-3 Hz cut is commented out.
  - The span of 2 to 3 orders of magnitude is now widened by 10% at both ends (1.8 to 3.3); before, only the upper end was.
  - "No correlation" is now judged on the paper's own bound, c < 0.4 and p > 0.01.
- **`fig6bde-excitability-controls-response`:** the statement says the responses span two orders of magnitude, but nothing tested it. The criterion now requires 1.8 to 2.2 orders.
- **`fig6c-proximal-speed-sensitivity`:** "no correlation with excitability" said "c < 0.4 or p > 0.01". It now says "and", as the paper writes it.

All of this is recorded under `checks`, with no claim id changed.

**Still open**
- The Fig 6 correlation values and p-values are printed only inside the figure, and no PDF of the main article was supplied, so they could not be read. The threshold for a "strong" correlation (|c| of 0.4 or more, p below 0.01) is my reading, built as the reverse of the paper's "no correlation" bound.
- Three readings have no number in the paper behind them:
  - the lower bound of 5 for "almost one order of magnitude";
  - the 50 to 200 Hz window for "around 100 Hz";
  - the unit of the leak conductance (325 or 32.5 µS/cm²).
- The paper doesn't say how the membrane time constant in the Methods was measured.

**Ready:** yes, `ready: true`. Only `claims/zerlaut-2017.yaml` was changed; nothing is committed or pushed.

## End of run

29 turns, 3 minutes, $1.22 at API prices, result: success.
