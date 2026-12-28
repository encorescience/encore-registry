# millman-2020 · claims-check · run 48151529894

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/ | grep -i millman; cat claims/millman-2020.yaml; python tools/claims_check.py claims/millman-2020.yaml paper/millman-2020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper/ | grep -i millman; wc -l claims/millman-2020.yaml; cat docs/protocol.md | sed -n '/Reader/,/^## /p' | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper/; sed -n '/^## Reader/,/^## [A-Z]/p' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/millman-2020.yaml paper/10.7554-elife.55130.txt; wc -c paper/10.7554-elife.55130.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/millman-2020.yaml"
}
```

```
1	# Claims for Millman, Ocker, Caldejon, Kato, Larkin, Lee, Luviano, Nayan, Nguyen, North, Seid,
2	# White, Lecoq, Reid, Buice & de Vries (2020), eLife 9:e55130, on dandiset 000039.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
5	# files; only its title and description on the archive (as recorded in papers/match/000039.yaml)
6	# were read.
7	#
8	# Text read: the version of record (open access), full text as served by Europe PMC (PMC7591255,
9	# JATS flattened): main text, Materials and methods, all figure and figure supplement legends. The
10	# paper has no separate supplement beyond its figure supplements, whose legends are in the text.
11	# No PDF was available, so values shown only inside figures (the fractions of Figure 2a, 2d and 2e,
12	# the p-values printed on Figure 2e, and the table Figure 1, source data 1) could not be read; no
13	# claim takes an expected value from them.
14	#
15	# Code read. The paper links github.com/AllenInstitute/Contrast_Analysis, archived at Software
16	# Heritage as swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 (commit c7ddda1, "added
17	# license"). That commit holds contrast_analysis.py (Figures 1 to 3 as first numbered),
18	# contrast_metrics.py, contrast_running.py, chisq_categorical.py, contrast_utils.py and
19	# SSN_flexible_size.py. The one later commit, 2994d41 (2020-11-25, "updated to python 3.7"), adds
20	# contrast_model_selection.py (Figure 2e fits), contrast_GLM.py (Figure 4), contrast_decoder.py
[... 553 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.55130.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passed: 31 claims, 0 problems. Now reading the Methods to check the criteria.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.55130.txt",
 "offset": 265,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/AllenInstitute/Contrast_Analysis.git && cd Contrast_Analysis && git log --oneline && ls
```

```
2994d41 updated to python 3.7
c7ddda1 added license
f0ed474 initial commit
8b2cf91 Initial commit
README.md
SSN_flexible_size.py
chisq_categorical.py
contrast_GLM.py
contrast_analysis.py
contrast_decoder.py
contrast_metrics.py
contrast_model_selection.py
contrast_running.py
contrast_single_cell_trace_figures.py
contrast_utils.py
duplicate_rois.csv
targeted_manifest.csv
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "def \|SbC\|percentile\|0.05\|num_shuffles\|200000\|1000" contrast_metrics.py | head -80; echo ----; cat chisq_categorical.py | head -80
```

```
15:def compute_error_curve(pooled_responses,use_CI=False):
32:def compute_CI(responses,interval=0.9,allow_nans=False):
36:    num_shuffles = int(trials_outside_interval/frac_outside_interval)
40:    bootstrapped_means = np.zeros((num_shuffles,num_conditions))
41:    for ns in range(num_shuffles):
49:    LB_idx = int(num_shuffles*tail_size)
50:    UB_idx = int(num_shuffles*(1.0-tail_size))
61:def calc_resultant(directions):
71:def calc_DSI(condition_responses):
85:def calc_OSI(condition_responses):
107:def condition_response_running(sweep_table,mean_sweep_events,is_run):           
145:def compute_mean_condition_responses(sweep_table,mean_sweep_events):
165:def compute_SEM_condition_responses(sweep_table,mean_sweep_events):
185:def test_SbC(session_ID,savepath):
192:    SbC_NLL = []
194:        SbC_NLL.append(condition_responses[nc,direction,max_contrast_idx])
196:    SbC_pvals = NLL_to_percentile(np.array(SbC_NLL))
198:    return SbC_pvals    
200:def compute_blank_subtracted_NLL(session_ID,savepath,num_shuffles=200000):
225:        blank_shuffle_sweeps = np.random.choice(num_sweeps,size=(num_shuffles*num_blanks,))
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 55,110p contrast_metrics.py; sed -n 185,200p contrast_metrics.py; grep -n "def compute_observed\|def compute_expected" -A8 chisq_categorical.py | head -30; grep -n "chisq_from_stim_table\|chi_square_all" *.py | head
```

```
sorted_means = np.sort(bootstrapped_means[:,condition])
        lower_bounds.append(sorted_means[LB_idx])
        upper_bounds.append(sorted_means[UB_idx])
    
    return np.array(lower_bounds), np.array(upper_bounds)

def calc_resultant(directions):
    
    x_comp = np.cos(np.pi*directions/180.0)
    y_comp = np.sin(np.pi*directions/180.0)
    
    resultant_magnitude = np.sqrt(x_comp.mean()**2+y_comp.mean()**2)
    resultant_theta = np.arctan(y_comp.mean()/x_comp.mean())
    
    return resultant_magnitude, resultant_theta

def calc_DSI(condition_responses):
    
    (num_cells,num_directions,num_contrasts) = np.shape(condition_responses)
    peak_dir, peak_con = get_peak_conditions(condition_responses)
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "def " contrast_analysis.py | head -100
```

```
60:def the_whole_trick(savepath):
72:def plot_Figure_1(df,savepath):
76:def plot_Figure_2(df,savepath):
98:def plot_Figure_2_supplement_1(df,savepath):
103:def plot_Figure_2_supplement_2(df,savepath):
107:def plot_Figure_3(df,savepath):
111:def plot_Figure_3_supplement_1(df,savepath):
115:def plot_Figure_4(df,savepath):
119:def plot_Figure_5(savepath):
131:def plot_fraction_responsive(df,savepath,verbose=True):
168:def plot_single_cell_examples(df,
198:def fluorescence_suppression(df,savepath):
265:def get_mean_condition_dff(stim_table,
287:def plot_all_waterfalls(df,savepath,scale='blank_subtracted_NLL'):
318:def get_cell_order_direction_sorted(df,area,cre,savepath):
336:def concatenate_contrasts(condition_responses):
345:def move_all_negative_to_bottom(cells_by_condition):
360:def plot_full_waterfall(cells_by_condition,
427:def make_direction_legend(savepath):
454:def plot_direction_vector_sum_by_contrast(df,savepath):
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 131,170p contrast_analysis.py; sed -n 198,265p contrast_analysis.py; sed -n 454,520p contrast_analysis.py; sed -n 721,770p contrast_analysis.py
```

```
def plot_fraction_responsive(df,savepath,verbose=True):
    
    colors = get_cre_colors()
    
    plt.figure(figsize=(6,4))
    ax = plt.subplot(111)
    ax.set_ylim(0.0,110)
    label_loc = []
    labels = []
    areas, cres = dataset_params()
    for i_a,area in enumerate(['VISp']):
        for i_c,cre in enumerate(cres):
            session_IDs = get_sessions(df,area,cre)
    
            if len(session_IDs) > 0:
    
                resp, blank, p_all = pool_sessions(session_IDs,area+'_'+cre,savepath) 
                x_pos = 8*i_a+i_c
                
                labels.append(shorthand(cre))
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 845,985p contrast_analysis.py; git show c7ddda1:contrast_analysis.py | grep -n "def uniform_direction_vector_sum" -A30
```

```
def plot_tuning_split_by_run_state(df,savepath):
    
    running_threshold = 1.0# cm/s
    directions,contrasts = grating_params()
    
    MIN_SESSIONS = 3
    MIN_CELLS = 3#per session
    
    areas, cres = dataset_params()
    for area in areas:
        for cre in cres[:4]:
    
            session_IDs = get_sessions(df,area,cre)
            num_sessions = len(session_IDs)
            
            if num_sessions >= MIN_SESSIONS:
            
                curve_dict = {}
                num_sessions_included = 0
                for i_session,session_ID in enumerate(session_IDs):
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "def dataset_params" -A8 contrast_utils.py; grep -n "def \|contrast\[\|contrasts\[\|0.6\|num_shuffles\|slope\|bounds\|p0\|AIC\|aic" contrast_model_selection.py | head -60
```

```
333:def dataset_params():
334-    
335-    areas = ['VISp']
336-
337-    cres = ['Vip-IRES-Cre',
338-            'Sst-IRES-Cre',
339-            'Cux2-CreERT2',
340-            'Rorb-IRES2-Cre',
341-            'Rbp4-Cre_KL100',
19:def get_best_model_idx(session_ID,savepath):
21:    if not os.path.isfile(savepath+str(session_ID)+'_model_AIC.npy'):
24:    model_AIC = np.load(savepath+str(session_ID)+'_model_AIC.npy')
25:    best_model = select_best_model(model_AIC)
33:def select_best_model(model_AIC):
35:    best_model = np.argmin(model_AIC,axis=1)
36:    non_significant = np.argwhere(np.isnan(model_AIC))[:,0]
40:def model_counts(best_model):
48:def LP_HP_model_selection(session_ID,savepath,do_plot=False):
50:    if os.path.isfile(savepath+str(session_ID)+'_model_AIC.npy'):
51:        model_AIC = np.load(savepath+str(session_ID)+'_model_AIC.npy')
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 33,124p contrast_model_selection.py; sed -n 231,290p contrast_model_selection.py
```

```
def select_best_model(model_AIC):
    # 0 is LP, 1 is HP, 2 is BP
    best_model = np.argmin(model_AIC,axis=1)
    non_significant = np.argwhere(np.isnan(model_AIC))[:,0]
    best_model[non_significant] = -1
    return best_model

def model_counts(best_model):
    num_LP = (best_model==0).sum()
    num_HP = (best_model==1).sum()
    num_BP = (best_model==2).sum()
    num_NS = (best_model==-1).sum()
    total = num_LP + num_HP + num_BP + num_NS
    return num_LP, num_HP, num_BP, num_NS, total
   
def LP_HP_model_selection(session_ID,savepath,do_plot=False):
    
    if os.path.isfile(savepath+str(session_ID)+'_model_AIC.npy'):
        model_AIC = np.load(savepath+str(session_ID)+'_model_AIC.npy')
        low_pass_params = np.load(savepath+str(session_ID)+'_LP_params.npy')
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "SVC\|cross_val\|cv=\|0.2\|Contrast\|subsample\|num_\|def " contrast_decoder.py | head -50
```

```
4:Created on Sun Aug 16 21:50:28 2020
12:from sklearn.svm import SVC
17:def decode_direction_from_running(df,savepath,save_format='svg'):
30:            num_sessions = len(session_IDs)
32:            if num_sessions > 0:
48:                        #(num_sweeps,num_cells) =  np.shape(mean_sweep_events)
58:                        is_low = sweep_table['Contrast'].values < 0.2
73:                        #for nc in range(num_cells):
98:    ax.set_ylim(0,25)
112:def decode_direction(X,y,num_subsamples=20):
114:    classifier = SVC()#KNN()
117:    for subsample in range(num_subsamples):
119:        scores = model_selection.cross_validate(classifier,
127:def balance_categories(X,y):
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 40,145p contrast_decoder.py
```

```
running_performance = []
                    for i_session,session_ID in enumerate(session_IDs):
                        
                        #mean_sweep_events = load_mean_sweep_events(savepath,session_ID)
                        mean_sweep_running = load_mean_sweep_running(session_ID,savepath)
                        
                        sweep_table = load_sweep_table(savepath,session_ID)
                        
                        #(num_sweeps,num_cells) =  np.shape(mean_sweep_events)
                        
                        is_blank = sweep_table['Ori'].isnull().values
                        blank_sweeps = np.argwhere(is_blank)[:,0]
                        sweep_directions = sweep_table['Ori'].values
                        
                        sweep_categories = sweep_directions.copy()
                        sweep_categories[blank_sweeps] = 360
                        sweep_categories = sweep_categories.astype(np.int) / 45
                        
                        is_low = sweep_table['Contrast'].values < 0.2
                        sweeps_included = np.argwhere(is_low)[:,0]
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "def \|3000\|MIN\|fit_regularized\|L1_wt\|alpha\|logspace\|0.01\|SIG_THRESH\|running_threshold\|blank" contrast_GLM.py | head -80
```

```
17:def model_GLM(df,savepath):
34:                res = glm.fit_regularized(method='elastic_net',
35:                                          alpha=lamb,
37:                                          L1_wt=1.0, # 1.0:all L1, 0.0: all L2
50:def plot_y(X,y,area,cre,savename,savepath):
56:    stat_resp, run_resp, stat_blank_resp, run_blank_resp = extract_tuning_curves(y)
61:    plot_pooled_mat(run_resp-run_blank_resp,area,cre,'GLM_run_'+savename,savepath)
62:    plot_pooled_mat(stat_resp-stat_blank_resp,area,cre,'GLM_stat_'+savename,savepath)
64:def extract_tuning_curves(y):
66:    condition_rows, blank_rows = get_condition_rows()
70:    stat_blank = y[blank_rows[0]]
71:    run_blank = y[blank_rows[1]]
73:    return stat_tuning, run_tuning, stat_blank, run_blank
75:def get_condition_rows():
80:    blank_rows = np.zeros((2,),dtype=np.int)
84:        #blank sweeps   
85:        blank_rows[run_state] = i_condition
93:    return condition_rows, blank_rows
95:def plot_param_CI(res,area,cre,savepath,PARAM_TOL=1E-2,save_format='svg'):
100:    CI = np.array(res.conf_int(alpha=0.05))
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 17,48p contrast_GLM.py; sed -n 95,103p contrast_GLM.py; sed -n 397,523p contrast_GLM.py
```

```
def model_GLM(df,savepath):
    
    for area in ['VISp']:
        for cre in ['Vip-IRES-Cre','Sst-IRES-Cre','Cux2-CreERT2']:
            
            session_IDs = get_sessions(df,area,cre)
            savename = shorthand(area)+'_'+shorthand(cre)
            if len(session_IDs) > 0:
                
                lamb = K_session_cross_validation(session_IDs,savename,savepath)
                
                print(shorthand(cre)+ ' lambda used: ' + str(lamb))
                
                X, y = construct_pooled_Xy(session_IDs,savepath)

                glm = sm.GLM(y,X,family=sm.families.Poisson())
                
                res = glm.fit_regularized(method='elastic_net',
                                          alpha=lamb,
                                          maxiter=200,
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "def \|linspace\|arange" SSN_flexible_size.py | head -60; git diff c7ddda1 2994d41 --stat -- SSN_flexible_size.py
```

```
12:def white_board():
24:def run_main_condition(savepath,save_format='svg'):
34:    input_strengths = np.linspace(0., Max_input,N_input_steps+1)
71:def VIP_SST_scale(W,net,savepath,steps_per_input=10):
75:    input_strengths = np.linspace(0., Max_input, N_input_steps+1)
77:    VIP_SST_scale = np.round(np.linspace(0.0,1.5,num=16),decimals=3)
117:                                   np.round(np.linspace(0.0,1.0,6),1),
123:                                   y_tick_vals = np.arange(0,100,20),
129:                                   np.round(np.linspace(0.0,1.0,6),1),
135:                                   y_tick_vals = np.arange(0,100,20),
141:                                   np.round(np.linspace(0.0,1.0,6),1),
147:                                   y_tick_vals = np.arange(0,100,20),
153:                                   np.round(np.linspace(0.0,1.0,6),1),
159:                                   y_tick_vals = np.arange(0,100,20),
169:                                np.round(np.linspace(0.0,1.0,6),1),
175:                                y_tick_vals = np.arange(0,100,20),
178:def PV_SST_ratio(W,net,savepath,steps_per_input=100):
182:    input_strengths = np.linspace(0., Max_input, N_input_steps+1)
184:    PV_SST_ratio = np.round(np.linspace(0.0,1.0,num=21),decimals=3)
248:                                   np.round(np.linspace(0.0,1.0,6),1),
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && git show c7ddda1:SSN_flexible_size.py | grep -n "^def \|linspace\|pv_frac\|vip_sst\|Max_input\s*=" | head -50; grep -n "Max_input\s*=\|N_input_steps\s*=\|pv_frac=\|def get_W" -A0 SSN_flexible_size.py
```

```
12:def white_board():
18:def run_model(savepath):
50:    input_strengths = np.linspace(0., 40., N_input_steps)
78:def init_net(biased_overrep=4,
101:def single_run(net,
150:def multiply_inputs(inputs,factors_by_celltype):
158:def add_inputs(inputs,inputs_to_celltype):
166:def inputs_to_rates(inputs,gain=.04,power=2.):
174:def has_reached_tol(updates,tol=0.00001):
181:def get_input_matrix(net,sigma_in,stim_ori=0.0,ori_max=180.0,bias_sigma=90.0):
226:def euler_flexible_size(net,
273:def get_connection_matrix(net,ori_max=180.0,sigma=30.,sigma_broad=100.,sigma_vip=30.):
310:def phi(x, gain=1., power=2.):
314:def plot_rates(rates,input_strengths,W,savename,savepath):
367:def plot_gain(rates,input_strengths,W,savename,savepath):
394:def extract_rates(rates):
410:def extract_population_rates(rates):
426:def plot_summed_tuning(rates,input_strengths,savepath,directions_to_sample=[0,45,90]):
481:def plot_connection_distributions(net,W,savepath):
504:                    ax.plot(np.linspace(-90,90,180),
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 1077,1130p contrast_analysis.py; sed -n 1203,1275p contrast_analysis.py; sed -n 107,145p contrast_metrics.py
```

```
def model_by_cre_CI_plot(df,savepath,num_shuffles=10000,save_format='svg'):
    
    plt.figure(figsize=(6,4))
    ax = plt.subplot(111)
    
    labels = []
    
    all_shuffle_HP = []
    session_HP_frac = []
    session_LP_frac = []
    specimen_IDs_by_cre = []
    
    x_vals = np.arange(6)*0.6
    
    areas, cres = dataset_params()
    for i_a,area in enumerate(['VISp']):
        for i_c,cre in enumerate(cres):
            session_IDs = get_sessions(df,area,cre)
    
            if len(session_IDs) > 0:
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && grep -n "def load_mean_sweep_events" -A30 contrast_utils.py | head -40; grep -n "def load_mean_sweep_running" -A25 contrast_utils.py | head -30
```

```
178:def load_mean_sweep_events(dandiset_path,session_ID):
179-    
180-    if os.path.isfile(dandiset_path+str(session_ID)+'_mean_sweep_events.npy'):
181-        mse = np.load(dandiset_path+str(session_ID)+'_mean_sweep_events.npy')
182-    else:
183-    
184-        nwb_path = get_nwb_path(dandiset_path,session_ID)
185-        nwb = h5py.File(nwb_path,mode='r')
186-        
187-        events = np.array(nwb['processing/brain_observatory_pipeline/l0_events/true_false_events/data'])
188-        sweep_table = load_sweep_table(dandiset_path,session_ID)
189-        
190-        num_neurons = np.shape(events)[0]
191-        num_sweeps = len(sweep_table)
192-        
193-        mse = np.zeros((num_sweeps,num_neurons))
194-        for sweep in range(num_sweeps):
195-            start_frame = int(sweep_table['Start'][sweep])
196-            end_frame = int(sweep_table['End'][sweep])
197-            mse[sweep] = np.mean(events[:,start_frame:end_frame],axis=1)
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Contrast_Analysis && sed -n 24,70p SSN_flexible_size.py
```

```
def run_main_condition(savepath,save_format='svg'):
    
    W = get_W()
    
    net = init_net()
    stim_oris = [0,30,60,90,-60,-30]

    Max_input = 80.0
    steps_per_input_strength = 10
    N_input_steps = int(steps_per_input_strength*Max_input)
    input_strengths = np.linspace(0., Max_input,N_input_steps+1)
    
    rates,currents = single_run(net,
                            W,
                            input_strengths,
                            stimulus_oris=stim_oris)
    
    plot_connection_distributions(net,W,savepath,save_format=save_format)
    
    for i_stim,stim_ori in enumerate(stim_oris):
[... 27 more lines not kept]
```

**Agent**

Checker passes. I spot-checked the paper's code (cloned to a temp dir) against each criterion that cites it. Most code citations hold. I found a few concrete problems and am applying the fixes now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "    percentile of the blank-subtracted response at 80% contrast, in the direction with the largest\n    80% response, is below 0.05.",
 "new_string": "    percentile of the blank-subtracted response at 80% contrast, in the direction whose\n    blank-subtracted percentile at 80% is largest (test_SbC takes the argmax over directions of\n    that score), is below 0.05."
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "    2 s presentation minus the mean over the 1 s before onset, averaged over cells. Reproduced when,\n    under one reading, the low contrast response is above zero and the high contrast response\n    below zero, each by more than its standard error over cells.",
 "new_string": "    2 s presentation minus the mean over the 1 s before onset, averaged over cells. Reproduced when,\n    under one reading, the low contrast response is above zero and the high contrast response\n    below zero, each by more than its standard error over cells. The legend shows only traces;\n    this measure and the one-standard-error rule are fixed by the reader."
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "    value: 13.5\n    tolerance: 3.0\n    unit: terms",
 "new_string": "    value: 13.65\n    tolerance: 2.85\n    unit: terms"
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "    fig2e-vip-low-sst-high holds for Sst. The cumulative distributions are reported.",
 "new_string": "    fig2e-vip-low-sst-high holds for Sst. The comparison of medians and the reading of \"varied\n    direction preference\" as no bias beyond the null bound are fixed by the reader. The cumulative\n    distributions are reported."
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "    the peak direction of at least 2% of responsive cells. The 2% floor is fixed by the reader for\n    \"tiled\".",
 "new_string": "    the peak direction of at least 2% of responsive cells. The comparison of medians and the 2%\n    floor for \"tiled\" are fixed by the reader."
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "    contrast response in both running and stationary trials, and every direction's low contrast\n    running response is above zero.",
 "new_string": "    contrast response in both running and stationary trials, and every direction's low contrast\n    running response is above zero. The paper gives no measure of \"broadly\"; the every-direction\n    rule is fixed by the reader."
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the model claims (fig5c, fig5d, fig5e) and the opening comment on the SSN code.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "  where: AllenInstitute/Contrast_Analysis, SSN_flexible_size.py, commit 2994d41 (Software Heritage\n    swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 for the archived version)\n  criterion: A simulation, no recorded data. Run SSN_flexible_size.py at 2994d41 (run_main_condition,\n    with get_W and init_net defaults, which follow the Methods, Stabilized supralinear network\n    model). Reproduced when the model VIP rate at the largest input is below its rate at zero\n    input for every stimulus direction, and the VIP rate is largest at 0 degrees and at an input\n    below the input of the SST peak.",
 "new_string": "  where: AllenInstitute/Contrast_Analysis, SSN_flexible_size.py, commit 2994d41 (the archived\n    commit c7ddda1 holds an earlier version, run_model, with inputs 0 to 40 only)\n  criterion: A simulation, no recorded data. Run SSN_flexible_size.py at 2994d41 (run_main_condition,\n    with get_W and init_net defaults, which follow the Methods, Stabilized supralinear network\n    model). Reproduced when the model VIP rate at the largest input is below its rate at zero\n    input for every stimulus direction, and the VIP rate is largest at 0 degrees and at an input\n    below the input of the SST peak. Reading \"low contrast\" as below the SST peak is fixed by the\n    reader. The paper gives no measure for the qualitative match of the SST and CUX2 population\n    tuning to Figure 3; it is shown and not scored."
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "    tolerance, the pyramidal and PV gain (slope of rate against input) is largest within one input\n    step of the VIP peak, and with the connection removed the pyramidal, PV and VIP rates at that\n    input are lower than with it. \"Large\" is not given a number.",
 "new_string": "    tolerance, the pyramidal and PV gain (slope of rate against input) is largest within 1 a.u. of\n    the VIP peak, and with the connection removed the pyramidal, PV and VIP rates at that input\n    are lower than with it. The 1 a.u. window (the tolerance of the VIP peak) is fixed by the\n    reader. \"Large\" is not given a number."
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "    current is more than half the increase in external input.",
 "new_string": "    current is more than half the increase in external input. The half bound for \"most\" is fixed\n    by the reader."
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/millman-2020.yaml",
 "old_string": "# cited as such; it postdates the paper by a month.",
 "new_string": "# cited as such; it postdates the paper by a month. SSN_flexible_size.py differs between the two:\n# c7ddda1 has only run_model (inputs 0 to 40), while 2994d41 adds run_main_condition (inputs 0 to\n# 80), the E-E stability analysis, VIP_SST_scale and PV_SST_ratio (Figure 5d to 5l)."
}
```

```
The file claims/millman-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'echo {}; sed -n "/^checks:/,\$p" {} | head -20'
```

```
claims/adams-2017.yaml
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
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
  - Open. Eq 1 and Eq 
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> claims/millman-2020.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig2d-vip-suppressed-by-contrast. The code reading picked the direction with the largest 80% response; test_SbC (contrast_metrics.py) takes the direction whose blank-subtracted percentile at 80% is largest. Corrected.
  - fig4-glm-sparse-weights. Value 13.5 with tolerance 3.0 gives 10.5 to 16.5, while the criterion states the range 12 to 15 widened by 10% of each bound, 10.8 to 16.5. Set value 13.65 and tolerance 2.85 to match.
  - fig5c-model-reproduces-tuning. The where field called c7ddda1 the archived version of the same code; its SSN_flexible_size.py has only run_model (inputs 0 to 40), with no run_main_condition, stability analysis or parameter sweeps. Said so, and added the same note to the header. Marked the reading of low contrast as below the SST peak as fixed by the reader, and said the SST and CUX2 parts of the statement are shown, not scored, as the paper gives no measure.
  - fig5d-vip-sst-ablation-gain. The gain peak had to lie within one input step of the VIP peak; run_main_condition steps the input by 0.1 a.u., far finer than the paper's "~10". Widened to 1 a.u. (the VIP peak tolerance) and marked as fixed by the reader.
  - fig2s2-vip-fluorescence-suppression, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions, fig3-cux2-low-over-high, fig5e-pv-weak-sst-strong-inhibition. Each criterion used a rule the paper does not give (the baseline-subtracted dF/F measure and one-SE rule; comparison of medians; no bias beyond the null bound for "varied"; every direction above zero for "broadly"; half of the added input for "most") without saying so. Each now says the rule is fixed by the reader.
  - Checked against the code at 2994d41 and c7ddda1, and found consistent with the criteria. The chi-square sums and 1000 shuffles (O1), the null band (O4, c7ddda1 two-sided 90% so its 95th percentile), the tie split for preferred direction, the decoder (contrast below 0.2, default SVC, 20 balanced subsamples), the model selection (60% left out, k 3, 3 and 4, per-contrast bootstrap likelihood), the hierarchical bootstrap, the Figure 3 run split (four trials each, three responsive cells, three sessions, cres[:4]) and the GLM (responsive cells, condition means times 3000, leave-one-session-out lambda grid, L1 weight 1).
  - Open. No PDF, so the per-line fractions of Figure 2a, 2d and 2e, the p-values printed on Figure 2e and Figure 1, source data 1 could not be read; no claim takes an expected value from them, and fig2e-pyramidal-layer-progression cannot be compared with the paper's p-values.
  - Open. The Methods state the GLM cost as squared error plus an L1 penalty fitted by iteratively reweighted least squares; the code fits a Poisson likelihood with an elastic-net L1 penalty. The criterion follows the code; the two may select different terms.
  - Open. Many criteria rest on reader-fixed thresholds for words the paper leaves unquantified ("virtually all", "nearly all", "substantial", "rare", "comparable", "consistent"); each says so, and outcomes resting on them are marked as resting on an assumption.
EOF
python tools/claims_check.py claims/millman-2020.yaml paper/10.7554-elife.55130.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked the file and it is ready for an attempt. I made fixes to 10 claims plus the header; none changed what a claim says.

**Checker result:** `claims/millman-2020.yaml: 31 claims, 30 quotes, 0 statistical values, 0 problems` (the same before and after my edits).

I read the paper's text and the analysis code at both commits, c7ddda1 (the archived copy) and 2994d41. I did not look at the dataset. Most of what the criteria cite from the code is accurate.

**Changes, by claim:**
- **fig2d-vip-suppressed-by-contrast:** the file chose the direction with the largest 80% response. The code (`test_SbC`) uses the direction with the largest blank-subtracted percentile at 80%. Corrected to match the code.
- **fig4-glm-sparse-weights:** a value of 13.5 ± 3.0 covers 10.5 to 16.5, but the criterion says 10.8 to 16.5 (the paper's 12 to 15, widened by 10%). Set it to 13.65 ± 2.85.
- **fig5c-model-reproduces-tuning:** the file said c7ddda1 holds the same model code. It holds only an earlier version (inputs 0 to 40, no stability analysis or parameter sweeps). I corrected the `where` field and added a note to the header. I also marked the "below the SST peak" reading as the reader's own choice. The SST and CUX2 parts of the statement are now shown but not scored, since the paper gives no measure for them.
- **fig5d-vip-sst-ablation-gain:** the window "within one input step" was 0.1 a.u. in the code, much tighter than the paper's "~10". I widened it to 1 a.u. and marked it as the reader's choice.
- **fig2s2, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions, fig3-cux2-low-over-high, fig5e:** each used a rule the paper doesn't give without saying so. Each now states that the reader fixed it.

**Open:**
- With no PDF, values shown only inside figures can't be read: the fractions in Figure 2a, 2d and 2e, the p-values on Figure 2e, and the counts in Figure 1, source data 1. No claim takes an expected value from them.
- The GLM fit differs between sources. The Methods describe squared error plus an L1 penalty; the code fits a Poisson likelihood with an L1 penalty. The criterion follows the code, and the two could select different terms.
- Many outcomes depend on thresholds the reader chose for unquantified words like "virtually all", "nearly all", "substantial", "rare" and "comparable". Each criterion says so.

The `checks` entry is appended with `ready: true`. Only `claims/millman-2020.yaml` was modified, and nothing is committed. The clone of the code is in `$TMPDIR`.

## End of run

37 turns, 3 minutes, $1.67 at API prices, result: success.
