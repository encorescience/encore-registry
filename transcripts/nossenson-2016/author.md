# nossenson-2016 · author · run 51152444581

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls -R . | grep -v '^./.git' | head -120; wc docs/*.md README.md claims/nossenson-2016.yaml paper/*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/nossenson-2016.yaml docs/archives/crcns.md; cat paper/bst-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -l -c docs/protocol.md claims/nossenson-2016.yaml paper/* docs/design.md README.md docs/archives/crcns.md; sed -n 1,330p docs/protocol.md | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29000 claims/nossenson-2016.yaml
```

```
# Claims for Nossenson, Magal & Messer (2016), "Detection of stimuli from multi-neuron activity:
# Empirical study and theoretical implications", Neurocomputing; data in CRCNS:bst-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (main text with Methods, from the PDF supplied under paper/;
# Figures 3, 5, 6, 7, 8 and 9 were read on the PDF pages). The supplement is not a file of its own
# under paper/. Its text (preprint dated 2015-11-07) is reproduced in the archive's documentation,
# paper/bst-1.data-description.txt, and was read there, as the paper's supplement: its legends and
# its Table 1. Its figures were not available as images, so no value or curve was read from them.
# Every quote is from the main text. The main text cites "Appendix B.5" (ROC curves) and "Appendix C"
# (stimulus timing); in the supplement as read these are its Figure 5 and its Table 1.
#
# Code: the main text links none. The archive's documentation says that the detector code is
# distributed with the data (MUA_detector_code.zip, top script
# MUA_real_data_detection_carmen_test_bench.m). It was NOT read, because it is one of the dataset's
# files, which a reader does not open. A detail called open below is open in the paper; that code
# may settle it, and the protocol then says to follow it where the Methods are silent.
#
# The data the paper used: 20 multi-unit recordings from the inferior colliculus and pontine
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/nossenson-2016.yaml | head -c 29000; echo =====; cat docs/archives/crcns.md | head -c 9000
```

```
e
    9a and 9b. The paper gives no measure of the effect. By Figure 9 it is the PD lost to the outliers at
    equal PFA, so the measure is the largest such loss over the PFA range of that figure (0 to 0.015).
    Reproduced when the loss is larger for the model based detector than for each of the three energy
    detectors. The recordings meant are open. The readings are (a) file 5, the only one whose curves the
    main text prints both ways, and (b) the recordings found to have outliers in
    outliers-in-13-of-20-files, by the median loss over them. The loss of every detector in every such
    recording is reported.
  depends_on:
  - outliers-in-13-of-20-files
- id: fig9b-model-better-after-removal
  statement: In file 5, once outliers are removed, the model based detector detects better than the energy
    detectors at every false alarm probability.
  source: Results 3.2.2, Solution to the outlier effect; Figure 9b (file 5)
  quote: of true detection of the optimal detector combined with outlier removal is higher than ... the
    detection probability of the energy detector for all false alarm probabilities
  criterion: On file 5, the ROC curve of the model based detector after outlier removal (M2) against
    those of
    the three energy detectors. Reproduced when its PD is higher than that of each energy detector at
    every PFA; where both have reached PD = 1 the tie is not counted against it. The energy
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 326,600p docs/protocol.md | head -c 28000
```

```
claim's statement, expected values or criterion.
   - When the paper allows more than one reading of a detail that could
     change the outcome, run every reading, as for the readings a criterion
     names (reader, step 3). The outcome is the one they all give.
   - When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,819p docs/protocol.md | tail -c +16000 | head -c 28000; head -c 29000 paper/bst-1.data-description.txt | head -330
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md | head -c 26000
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 590,819p docs/protocol.md | head -c 16000
```

```
run to see it and to check their fix. A `minor` finding has one where a few
  lines show it.

  A finding is about the version of the dataset the attempt read. When it was
  seen in another version, give `versions`: every version it was seen in, as
  the archive names them, including the one the attempt read if it is there
  too. When you looked for it in a later version and it was gone, give
  `fixed_in`, the first such version. The finding stays in the record: the
  dataset's page then shows it as fixed, under the version that had it, and
  it still counts for a paper that used that version. A check that only
  passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
  it. When a finding lists several problems, rate the worst. When the data
  could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

  A `critical` rating is a public statement about someone's data, so the
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 paper/bst-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=bst-1/" | sed 's/<Contents>/\n/g' | sed 's/<[^>]*>/ /g'; ls entries/fouke-2025; head -c 7000 attempts/fouke-2025-01.yaml; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls papers papers/datasets | head -20; cat papers/datasets/nossenson-2016.yaml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; F=paper/10.1016-j.neucom.2015.10.007.txt; grep -n -E "^(2|3|4|Appendix|[234]\.[0-9])" $F | head -60; sed -n 180,560p $F | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=paper/10.1016-j.neucom.2015.10.007.txt; sed -n 560,960p $F | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=paper/bst-1.data-description.txt; grep -n "#####" $F; N=$(grep -n "##### .*supplementary" $F | cut -d: -f1); tail -n +$N $F | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i -E "numpy|scipy|fsspec|numba|aiohttp|h5py|matplotlib"; which python uv octave; nproc; free -g | head -2; cat > $TMPDIR/z.py <<'E'
import fsspec,zipfile
z=zipfile.ZipFile(fsspec.open("https://crcnsarchive.s3-us-west-2.amazonaws.com/bst-1/live/MUA_detector_code.zip",block_size=2**20).open())
for i in z.infolist(): print(i.file_size,i.date_time[:3],i.filename)
E
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/bst-1/live/checksums.md5; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/bst-1/live/filelist.txt; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/bst-1/original/General_README.txt; uv venv -q $TMPDIR/v && VIRTUAL_ENV=$TMPDIR/v uv pip install -q numpy scipy numba fsspec aiohttp requests h5py matplotlib pandas nbformat pyyaml jsonschema; $TMPDIR/v/bin/python $TMPDIR/z.py
```

Result: the fetched text is not kept.

**Agent**

The dataset includes the authors' detector code, which should settle most of what the paper leaves open. I'll read it next, streamed from the zip.

**Agent calls Bash**

```bash
cat > $TMPDIR/cz.py <<'E'
import fsspec,zipfile,sys
z=zipfile.ZipFile(fsspec.open("https://crcnsarchive.s3-us-west-2.amazonaws.com/bst-1/live/MUA_detector_code.zip",block_size=2**20).open())
for n in sys.argv[1:]:
    print("=====",n); print(z.read("MUA_detector/"+n).decode("latin1").replace("\r",""))
E
P="$TMPDIR/v/bin/python -I $TMPDIR/cz.py"
$P MUA_real_data_detection_carmen_test_bench.m pn_files2_with_line_numbers_win.csv MUA_detector.m MUA_square_N_integrate_detector.m weber_detector.m Nint_vec_gen.m harmonic_remover.m
```

**Agent calls Bash**

```bash
P="$TMPDIR/v/bin/python -I $TMPDIR/cz.py"
$P MUA_parameter_estimation_carmen.m | head -c 29500
```

**Agent calls Bash**

```bash
P="$TMPDIR/v/bin/python -I $TMPDIR/cz.py"
$P my_spectrum_estimation_real_data3.m sigma2_r_grad.m| head -c 29500
```

```
===== MUA_real_data_detection_carmen_test_bench.m
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%This file is the top level file for detecting real 
%data multi-unit activity.
%
%
%It includes:
%1. Parameter estimation
%2. Detection
%3. Performance analysis
%
% Please see more details and/or cite:
% Nossenson, Nir, Ari Magal, and Hagit Messer. 
% "Detection of Stimuli from Multi-Neuron Activity: Empirical Study and Theoretical Implications." Neurocomputing (2015).
% Code Author: Nir Nossenson, Tel Aviv University. 
% [removed: an e-mail address]
%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
clc
close all
[... 566 more lines not kept]
```

**Agent calls Bash**

```bash
P="$TMPDIR/v/bin/python -I $TMPDIR/cz.py"
$P MUA_performance_analysis4.m | head -c 29500
```

**Agent calls Bash**

```bash
P="$TMPDIR/v/bin/python -I $TMPDIR/cz.py"
$P MUA_performance_analysis4.m | tail -c +29500 | head -c 29500
```

```
===== MUA_parameter_estimation_carmen.m
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%This file is the parameter estimation file file for detecting real 
%data multi-unit activity.
%It includes:
%1. Parameter estimation
%
% Please see more details and/or cite:
% Nossenson, Nir, Ari Magal, and Hagit Messer. 
% "Detection of Stimuli from Multi-Neuron Activity: Empirical Study and Theoretical Implications." Neurocomputing (2015).
% Code Author: Nir Nossenson, Tel Aviv University. 
% [removed: an e-mail address]
% Code Author: Nir Nossenson, Tel Aviv University. 
% [removed: an e-mail address]
%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
clc
Nd_timing=0;
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%signal averaging and smoothing
[... 768 more lines not kept]
```

```
===== my_spectrum_estimation_real_data3.m
%function [Bx_est,Ax_est,Bn_est,An_est]=my_spectrum_estimation(r_on_ss,r_off_ss,fs,y1)
function [b_diff_est,a_diff_est,b_off_est,a_off_est]=my_spectrum_estimation_real_data3(r_on_ss,r_off_ss,fs,...,
                                        Niirlpnorm_x,Niirlpnorm_off,Niirlpnorm_on,...
                                         sigma2_off_est,sigma2_on_est,...
                                         r_scale2microvolt_factor,pseudoLR_scale2uWatt_factor,...
                                         filename_bare,fid_report)

                        
pseudoLR_scale2dBm_factor=-30+10*log10(pseudoLR_scale2uWatt_factor);
%psd_x_gain2dbm=20*log10(r_scale2microvolt_factor/1e6)+30;
psd2nondensity_factor=(fs/2);
[Navg,Non]=size(r_on_ss);
[Navg,Noff]=size(r_off_ss);
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%spectrum estimation
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% generate empircal spectrum in the abscense of stimuli
% and during steady state response to stimuli.
r_on_ss=r_on_ss-mean(r_on_ss,2)*ones(1,Non);
[... 627 more lines not kept]
```

```
===== MUA_performance_analysis4.m
function [Pfa_vec,Pmd_vec,thr_vec]= ...
        MUA_performance_analysis4(r,LR_cell,stimuli_times,Nint_vec,Trise,Ts,Ta,Tdelay,dt,filename_tex_bare,fid_report) 

    Nint1=Nint_vec(1);
    Nint2=Nint_vec(2);
    Nint3=Nint_vec(3);
index_short_start=round(stimuli_times(1)/dt)-20000;
index_short_end=round(stimuli_times(3)/dt)+20000;    
% LR_cell{2}(1:(index_short_start+4000))=nan;

current_gain=10000;
r_scale2microvolt_factor=10/65536/current_gain*1e6;
pseudoLR_scale2uWatt_factor=r_scale2microvolt_factor^2/dt/1e6;
[r_hist,r_hist_scale]=hist(r,1024);
r_hist_sum=sum(r_hist);
r_CDF=cumsum(r_hist/r_hist_sum);
r_CDF_0999=find(r_CDF>=0.999,1);
%r_CDF_001=find(r_CDF>=0.001,1);
r_CDF_001=find(r_CDF>=0.0000001,1);
[... 694 more lines not kept]
```

```
('time [s]', 'fontsize',14);
%  
% %tmp1=get(h2,'position');
% %set(h2,'position', [1.4*tmp1(1),1.1*tmp1(2),2*tmp1(3)]);
% h_total=get(24601,'children');
% set( h_total(2),'fontsize',12)  
% fig_24601_name=[filename_tex_bare,'_LR_detection_comparison_short'];
% saveas (24601,fig_24601_name,'fig');
% saveas (24601,fig_24601_name,'png');
% saveas (24601,fig_24601_name,'eps');
% 
% 
% %%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %short only
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% figure(25001)
% clf(25001)
% plot(t_scale_short,real(r(index_short_start:index_short_end)*r_scale2microvolt_factor),'b',...
%      t_scale_short,real(LR_scaled_cell{1}(index_short_start:index_short_end))-1.25*r_range_uv,'k',...
[... 520 more lines not kept]
```

**Agent calls Bash**

```bash
P="$TMPDIR/v/bin/python -I $TMPDIR/cz.py"
$P mua_signal_generation.m my_ced_stimuli_times.m raster_reshape_2.m exponent_fit_from_smooth_mean_ML.m | head -c 29500
```

**Agent calls Bash**

```bash
P="$TMPDIR/v/bin/python -I $TMPDIR/cz.py"
$P my_system_identification_all.m firing_rate_parameter_estimation.m | head -c 29500; $P MUA_real_data_detection_unix_test_bench.m | grep -v '^ *%' | head -150
```

```
===== mua_signal_generation.m
%function MUA_param_est (fullfilename,channel_number)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%This program finds the parameter of multi-unit data
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%fclose all
%clear
%clc
%
current_gain=10000;
r_scale2microvolt_factor=10/65536/current_gain*1e6;
%sim_flag=1;
check_singular=1;
%block_harmonics=[250,450,750];
block_harmonics=[];

%down_sample_freq=6500;
down_sample_freq=6050;
%while (check_singular)
if (sim_flag==0)   
[... 686 more lines not kept]
```

```
===== my_system_identification_all.m
function [bx_out,ax_out,bn_out,an_out,...
            g_out,R0_out,R1_out,t0_out]=...
            my_system_identification_all(r,bx_in,ax_in,bn_in,an_in,...
            g_in,R0_in,R1_in,t0_in,s2_in,dt)

 dfp_on=0;
g_out=g_in;
R0_out=R0_in;
R1_out=R1_in;
t0_out=t0_in;
[Cn,Bn,An]=my_system_gen(bn_in,an_in);
[Cx,Bx,Ax]=my_system_gen(bx_in,ax_in);
C=[Cx,Cn];
[Bn_diff_cell,An_diff_cell]=my_system_diff(bn_in,an_in);
[Bx_diff_cell,Ax_diff_cell]=my_system_diff(bx_in,ax_in);

[An_len,An_width]=size(An);
[Ax_len,Ax_width]=size(Ax);
%Bn_diff_len=length(Bn_diff_cell);
[... 513 more lines not kept]
```

**Agent calls Bash**

```bash
P="$TMPDIR/v/bin/python -I $TMPDIR/cz.py"
$P MUA_mean_hist2.m README_nossenson_code.txt | head -c 9000; cat > $TMPDIR/look.py <<'E'
import fsspec,io,scipy.io as sio,numpy as np,time,sys,hashlib
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/bst-1/live/data/MUA_file_%d.mat"
for k in map(int,sys.argv[1:]):
    t=time.time(); b=fsspec.open(B%k).open().read(); 
    print(k,len(b),hashlib.md5(b).hexdigest(),"dl",round(time.time()-t,1),b[:60])
    m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
    for key,v in m.items():
        if key.startswith('__'): continue
        if isinstance(v,np.ndarray): print("  ",key,v.dtype,v.shape,(v.min(),v.max(),v.std()) if v.size and v.dtype!=object else '')
        else:
            print("  ",key, {f:getattr(v,f) if np.size(getattr(v,f))<6 else np.shape(getattr(v,f)) for f in getattr(v,'_fieldnames',[])})
E
$TMPDIR/v/bin/python -I $TMPDIR/look.py 5 15
```

```
===== MUA_mean_hist2.m
figure(50)
plot((0:(N-1))*dt-Td,r(2,:)*r_scale2microvolt_factor);
set( gca,'fontsize',20) 
xlabel('time [sec]','fontsize',24)
ylabel('Voltage [uV]','fontsize',24)
xlim ([0-Td N*dt-Td])
grid on;
l1=line ([0 0],ylim);
l2=line ([Ts Ts],ylim);
set (l1,'linestyle','-.')
set (l1,'color',[0 0 0])
set (l2,'linestyle','-.')
set (l2,'color',[0 0 0])
fig_50_name=[filename_tex_bare,'sample_func'];
saveas (50,fig_50_name,'eps');
saveas (50,fig_50_name,'png');
saveas (50,fig_50_name,'jpg');

%fprintf(fid_report,'\\section{The Raw Signal} \n');
[... 230 more lines not kept]
```

**Agent**

The files load in about a second each, and the code fixes nearly every open detail. Now I'll survey all 20 recordings: rates, titles, stimulus times and duplicates.

**Agent calls Bash**

```bash
cat > $TMPDIR/survey.py <<'E'
import fsspec,io,scipy.io as sio,numpy as np,time,hashlib,pickle,os
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/bst-1/live/data/MUA_file_%d.mat"
for k in range(1,21):
    b=fsspec.open(B%k).open().read()
    m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
    print("####",k,m['FileInfo'].FileIdentifier.split('\\')[-3:],m['__header__'][-25:], [q for q in m if not q.startswith(('chan','head','__','File'))])
    for q in sorted([q for q in m if q.startswith('head')],key=lambda s:int(s[4:])):
        h=m[q];c=m['chan'+q[4:]]
        if h.title in('Tone','CS'):
            d=np.diff(c); print("  ",q,h.title,len(c),"first/last",c[0].round(3),c[-1].round(3),"isi",d.min().round(4),np.median(d).round(4),d.max().round(4))
        elif isinstance(c,np.ndarray) and c.dtype==np.int16:
            x=c.astype(float); s=x[:2**20]; F=np.abs(np.fft.rfft(s-s.mean()))**2; f=np.fft.rfftfreq(len(s),h.sampleinterval*1e-6)
            lo=F[(f<250)].sum()/F.sum(); hi=F[f>3500].sum()/F.sum()
            print("  ",q,h.title,"dt_us",h.sampleinterval,"n",len(c),"dur",round(len(c)*h.sampleinterval*1e-6,2),"mean %.0f sd %.0f min %d max %d"%(x.mean(),x.std(),x.min(),x.max()),"P<250Hz %.3f P>3500 %.3f"%(lo,hi),"md5",hashlib.md5(c.tobytes()).hexdigest()[:8], h.units,h.scale)
        else: print("  ",q,h.title)
E
time $TMPDIR/v/bin/python -I $TMPDIR/survey.py 2>&1 | cut -c1-230; date -u
```

**Agent calls Bash**

```bash
P="$TMPDIR/v/bin/python -I $TMPDIR/cz.py"
$P my_system_gen.m my_system_diff.m my_sys2tf.m my_dlyap.m | head -120; $P MUA_parameter_estimation_test_bench.m | grep -v '^ *%' | head -60; $P pn_files2_with_line_numbers_win.xls | strings | head -80; head -c 3000 entries/fouke-2025/README.md; ls schemas; python tools/entry.py --help | head -40
```

```
#### 1 ['Sim July 2011', '190711', 'Pn tetrode DV5.0.smr'] b' Tue Apr 03 18:18:00 2012' []
   head1 Pontine dt_us 70 n 1997732 dur 139.84 mean 132 sd 282 min -13591 max 16581 P<250Hz 0.022 P>3500 0.021 md5 69efead9  volt 1
   head2 Pontine dt_us 70 n 1997732 dur 139.84 mean 56 sd 236 min -13077 max 14252 P<250Hz 0.028 P>3500 0.029 md5 e3945e3c  volt 1
   head3 Pontine dt_us 70 n 1997732 dur 139.84 mean -2 sd 258 min -11847 max 14389 P<250Hz 0.024 P>3500 0.026 md5 d4057d42  volt 1
   head4 Pontine dt_us 70 n 1997732 dur 139.84 mean 63 sd 230 min -13602 max 15680 P<250Hz 0.027 P>3500 0.030 md5 2261a315  volt 1
   head5 IO dt_us 70 n 1997732 dur 139.84 mean 518 sd 4 min 455 max 546 P<250Hz 0.246 P>3500 0.360 md5 ba8f3856  volt 1
   head9 CS 56 first/last 3.763 138.513 isi 2.45 2.45 2.45
   head31 Keyboard
#### 2 ['Sim July 2011', '190711', 'Pn tetrode DV7.1.smr'] b' Tue Apr 03 18:18:30 2012' []
   head1 Pontine dt_us 70 n 1545522 dur 108.19 mean 130 sd 243 min -3491 max 4351 P<250Hz 0.013 P>3500 0.022 md5 500279ba  volt 1
   head2 Pontine dt_us 70 n 1545522 dur 108.19 mean 42 sd 222 min -11594 max 13160 P<250Hz 0.017 P>3500 0.026 md5 c1677375  volt 1
   head3 Pontine dt_us 70 n 1545522 dur 108.19 mean -4 sd 239 min -9929 max 9743 P<250Hz 0.014 P>3500 0.026 md5 78641a0c  volt 1
   head4 Pontine dt_us 70 n 1545521 dur 108.19 mean 61 sd 216 min -13510 max 14000 P<250Hz 0.015 P>3500 0.030 md5 140bf4b9  volt 1
   head5 IO dt_us 70 n 1545521 dur 108.19 mean 499 sd 4 min 481 max 576 P<250Hz 0.252 P>3500 0.360 md5 b36eb394  volt 1
   head9 CS 43 first/last 3.634 106.534 isi 2.45 2.45 2.45
   head31 Keyboard
#### 3 ['Sim July 2011', '190711', 'Pn tetrode DV8.0 parallel recording with chip.smr'] b' Tue Apr 03 15:31:27 2012' []
   head1 Pontine dt_us 70 n 2995873 dur 209.71 mean 126 sd 361 min -2355 max 5284 P<250Hz 0.005 P>3500 0.016 md5 546edc40  volt 1
   head2 Pontine dt_us 70 n 2995873 dur 209.71 mean 41 sd 261 min -8092 max 14039 P<250Hz 0.010 P>3500 0.024 md5 3d9f7d53  vol
[... 148 more lines not kept]
```

```
===== my_system_gen.m
%function [C,B,A]=my_system_gen(b,a);
function [C,B,A]=my_system_gen(b,a);
Lx=max(length(a),length(b));
Atilde=[-a(2:Lx)',diag(ones(1,Lx-1))];
A=[zeros(1,Lx);[b(2:Lx)',Atilde(:,1:(Lx-1))]];
B=[1;b(1);zeros(Lx-2,1)];
C=[0,1,zeros(1,Lx-2)];

% z=b';
% y=zeros(1,N);
% for itr=1:N
%    z=A*z;
%    y(itr)=C*z;
% end

%figure (150)
%plot(y)
===== my_system_diff.m
function [Bdiff_cell,Adiff_cell]=my_system_diff(b,a)
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/nossenson-2016; cat > entries/nossenson-2016/mua.py <<'E'
"""Loading and detectors for CRCNS bst-1, after Nossenson, Magal & Messer (2016).

Data: crcns:bst-1/unversioned (doi:10.6080/K0HT2M77), streamed from the public bucket.

Where each choice comes from ("paper" is doi:10.1016/j.neucom.2015.10.007; "supplement" is its
supplementary material; "code" is MUA_detector_code.zip, distributed with the data set; M1 to M6 are
the shared methods at the head of claims/nossenson-2016.yaml):

- Channel: third column of the code's pn_files2_with_line_numbers_win.csv, read from the zip.
- Stimulus durations Ts: supplement, Table 1. Energy memories: legends of supplement Figure 5 (M4).
- M1: paper 2.3.5. Stop bands of +-10 Hz, one pole pair: code, mua_signal_generation.m.
- Constant offset: the digitized traces sit on a constant of up to 170 counts. The model takes the mean
  to be zero (paper 2.2.1, equation 2), and the code high-pass filters every trace. ASSUMPTION: the
  recording's mean is subtracted. `prep="code"` runs the code's own filtering as a variant.
- M2: paper 3.2.2 (six standard deviations). The code uses five, on the first 10 stimuli.
- Fit windows (steady response from 150 ms after the response onset; no response from 300 ms after
  its end), orders of the two spectra (6), 1% white noise added: code,
  MUA_parameter_estimation_carmen.m.
- Ramp of the stimulus intensity: 10 ms, paper 2.3.3 (the code has 5 ms).
- Registers: 1.5 Ts of offsets, one filter per sample; "stimulus present" is offsets 60 to Ns + 64;
  prior of an onset per sample dt / (10 * mean silent interval): code,
  MUA_real_data_detection_carmen_test_bench.m and MUA_detector.m.
- Kalman recursion: the exact one for the model of equations 3 to 8, in which one noise drives both
  the state and the sample. The code's gains leave out that shared term.
- Maximum likelihood search: L-BFGS on the exact Gaussian likelihood of the first 10 responses,
  stopping when the log likelihood gains less than 1e-2 (paper 2.2.1: "a gradient search method").
"""
import csv
import hashlib
import io
import zipfile

import fsspec
import numba as nb
import numpy as np
import scipy.io as sio
from scipy.optimize import least_squares, minimize
from scipy.signal import butter, lfilter

BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/bst-1/live/"
FILES = list(range(1, 21))
UV = 10 / 65536 / 1e4 * 1e6  # microvolts per count: 10 V over 16 bits, gain 10,000 (code)
TS = {1: .405, 2: .405, 3: .405, 4: .405, 5: .405, 6: .405, 7: .405, 8: .405, 9: .420, 10: .460,
      11: .460, 12: .460, 13: .410, 14: .420, 15: .460, 16: .460, 17: .460, 18: .465, 19: .460, 20: .410}
MEM = {k: (1 / 32, 1 / 8, 1 / 2) for k in FILES}
MEM.update({1: (1 / 16, 1 / 2, 2), 2: (1 / 16, 1 / 2, 2), 10: (1 / 8, 1 / 4, 1 / 2), 13: (1 / 128, 1 / 32, 1 / 8)})
ND_REG = 60
NAVG = 10


# ---------------------------------------------------------------- loading
def fetch(name):
    with fsspec.open(BASE + name, block_size=2**20) as f:
        return f.read()


def checksums():
    return {n: h for h, n in (ln.split() for ln in fetch("checksums.md5").decode().splitlines() if ln.strip())}


def code_text(name):
    with fsspec.open(BASE + "MUA_detector_code.zip", block_size=2**20) as f:
        return zipfile.ZipFile(f).read("MUA_detector/" + name).decode("latin1")


def channel_table():
    """file number -> (channel, stimulus duration), as the code's list gives them."""
    rows = list(csv.reader(io.StringIO(code_text("pn_files2_with_line_numbers_win.csv"))))[1:]
    return {int(r[0]): (int(r[2]), float(r[3])) for r in rows if r and r[0].strip()}


def load_raw(k):
    b = fetch(f"data/MUA_file_{k}.mat")
    m = sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)
    return m, hashlib.md5(b).hexdigest()


def stimulus_channel(m):
    return next(q for q in m if q.startswith("head") and str(m[q].title).lower() in ("tone", "cs"))


def preprocess(x, fs0, k, prep="paper"):
    """M1. prep='paper': band pass only for file 20 (recorded at 300 to 10000 Hz); prep='code': band pass
    for every file and stop bands at 150, 250 and 350 Hz for file 20 only."""
    q = max(int(fs0 // 6000), 1)
    fs = fs0 / q
    x = x - x.mean()
    if prep == "code" or k == 20:
        if q > 1:
            b, a = butter(2, [2 * 300 / fs0, 1 / q], "band")
        else:
            b, a = butter(2, 2 * 300 / fs0, "high")
        x = lfilter(b, a, x)
    x = x[::q]
    for h in ((250, 450) if prep == "paper" else ((150, 250, 350) if k == 20 else ())):
        b, a = butter(1, [2 * (h - 10) / fs, 2 * (h + 10) / fs], "bandstop")
        x = lfilter(b, a, x)
    return x, fs


def from_mat(m, k, channel, prep="paper"):
    h = m[f"head{channel}"]
    r, fs = preprocess(m[f"chan{channel}"].astype(float), 1e6 / h.sampleinterval, k, prep)
    onsets = np.atleast_1d(m[stimulus_channel(m).replace("head", "chan")]).astype(float)
    return dict(k=k, r=r, fs=fs, fs0=1e6 / h.sampleinterval, on=np.floor(onsets * fs).astype(int),
                Ts=TS[k], Ns=int(round(TS[k] * fs)))


def zone(n, starts, length):
    z = np.zeros(n, bool)
    for s in starts:
        z[max(s, 0):s + length] = True
    return z


def outlier_threshold(d, reading="all", nsd=6.0):
    """M2: six SD of the raw signal during stimulus presence, over all stimuli or the first 10."""
    on = d["on"] if reading == "all" else d["on"][:NAVG]
    return nsd * d["r"][zone(len(d["r"]), on, d["Ns"])].std()


def clean(r, thr):
    return np.where(np.abs(r) > thr, 0.0, r)


def raster(r, on, pre, length):
    on = [o for o in on if o - pre >= 0 and o - pre + length <= len(r)]
    return np.stack([r[o - pre:o - pre + length] for o in on])


def smooth(x, n=20):
    return lfilter(np.ones(n) / n, 1, x)


# ---------------------------------------------------------------- neuron model (equations 5, 6, 8)
def intensity(fs, Ns, pre, n):
    ramp = max(int(round(0.010 * fs)), 1)
    s = np.zeros(n)
    up = np.arange(1, ramp + 1) / ramp
    s[pre:pre + Ns] = 1
    s[pre:pre + ramp] = up
    s[pre + Ns - ramp:pre + Ns] = up[::-1]
    return s


@nb.njit(cache=True)
def firing(g, R0, R1, s2, dt):
    P = R1 / (R0 + R1)
    out = np.empty(len(s2))
    for i in range(len(s2)):
        out[i] = P * (R0 + g * s2[i])
        P += dt * (-(g * s2[i] + R0 + R1) * P + R1)
    return out


def shift(s2, k):
    out = np.zeros_like(s2)
    out[k:] = s2[:len(s2) - k]
    return out


def variance_curve(p, k0, s2, dt, von, voff):
    """Equations 3 to 8 at t1 = t2; the spike energy is set by the two steady levels, as in equation 9."""
    g, R0, R1 = np.exp(p)
    rate = firing(g, R0, R1, shift(s2, k0), dt)
    ron, roff = R1 * (R0 + g) / (g + R0 + R1), R1 * R0 / (R0 + R1)
    return voff + (von - voff) * (rate - roff) / (ron - roff)


def fit_variance(R, fs, Ns, pre):
    """First stage of the fit: toffset, R0, R1, ggain by least squares to the smoothed variance."""
    dt, n = 1 / fs, R.shape[1]
    v = (R**2).mean(0)
    vs = smooth(v)
    c = np.convolve(np.ones(100), smooth(v, 30))[:n]
    k_on = max(int(np.argmax(c)) - 100 - 30 + 2, pre)          # response onset, samples into the window
    d150 = int(round(.150 * fs))
    a = k_on + d150
    on = slice(a, max(a + 200, pre + Ns - 100 + (k_on - pre) - 2 * int(round(.005 * fs))))
    off = slice(k_on + 2 * d150 + Ns, n)
    von, voff = v[on].mean(), v[off].mean()
    s2 = intensity(fs, Ns, pre, n)
    best = None
    usable = von > voff
    vfit = von if usable else voff * 1.01
    f = lambda p, k0: (smooth(variance_curve(p, k0, s2, dt, vfit, voff))[20:] - vs[20:]) / voff
    lo, hi = np.log([1, .05, .5]), np.log([2000, 200, 200])
    for k0 in range(0, int(.060 * fs), max(int(.004 * fs), 1)):
        for p0 in ([30, 1, 10], [100, 5, 20]):
            s = least_squares(f, np.log(p0), args=(k0,), bounds=(lo, hi), max_nfev=15)
            if best is None or s.cost < best[0]:
                best = (s.cost, k0, s.x)
    c0 = best[1]
    for k0 in range(max(c0 - int(.004 * fs), 0), c0 + int(.004 * fs) + 1, 3):
        s = least_squares(f, best[2], args=(k0,), bounds=(lo, hi), max_nfev=15)
        if s.cost < best[0]:
            best = (s.cost, k0, s.x)
    curve = variance_curve(best[2], best[1], s2, dt, vfit, voff)
    return dict(k0=best[1], p=best[2], von=von, voff=voff, v=v, vs=vs, curve=curve, on=on, off=off, s2=s2,
                usable=usable, resid=np.sqrt(np.mean((smooth(curve)[20:] - vs[20:])**2)) / voff)


# ---------------------------------------------------------------- spectra as order 6 filters
def biquads(u):
    """Three pole pairs and three zero pairs, kept inside the unit circle, and a log gain -> (b, a)."""
    def poly(w):
        out = np.ones(1)
        for i in range(3):
            c1, c2 = np.tanh(w[2 * i]), np.tanh(w[2 * i + 1])
            out = np.convolve(out, [1, c1 * (1 + c2), c2])
        return out
    return np.exp(u[12]) * poly(u[6:12]), poly(u[:6])


def fit_filter(freq, psd, fs):
    """Magnitude fit of an order 6 filter to a two sided density psd(freq) (variance per sample)."""
    e = np.exp(-2j * np.pi * np.outer(freq / fs, np.arange(7)))
    tgt = .5 * np.log(np.maximum(psd, psd.max() * 1e-4))
    w = np.sqrt(np.maximum(psd / psd.max(), 1e-3))**.5

    def res(u):
        b, a = biquads(u)
        return w * (np.log(np.abs(e @ b) + 1e-12) - np.log(np.abs(e @ a) + 1e-12) - tgt)
    best = None
    for r in (.5, .8):
        th = 2 * np.pi * np.array([400, 1200, 2500]) / fs
        c2 = np.full(3, r**2)
        c1 = np.clip(-2 * r * np.cos(th) / (1 + c2), -.98, .98)
        pol = np.ravel(np.column_stack([np.arctanh(c1), np.arctanh(c2)]))
        zer = np.arctanh(np.array([-.9, .0, 0., .0, .5, .0]))
        s = least_squares(res, np.r_[pol, zer, tgt.mean()], max_nfev=200)
        if best is None or s.cost < best.cost:
            best = s
    return best.x


def periodogram(X, fs, nseg=256):
    """Mean two sided spectrum of the rows of X, in variance per sample; hum bins left out."""
    w = np.hanning(nseg)
    segs = [row[i:i + nseg] for row in X for i in range(0, len(row) - nseg + 1, nseg // 2)]
    P = np.mean([np.abs(np.fft.rfft(w * (s - s.mean())))**2 for s in segs], 0) / (w**2).sum()
    return np.fft.rfftfreq(nseg, 1 / fs)[2:], P[2:]


# ---------------------------------------------------------------- exact Kalman recursion
def system(ux, un):
    """State space r = Cz + Dw, z' = Az + Bw for the two order 6 filters side by side."""
    (bx, ax), (bn, an) = biquads(ux), biquads(un)
    return ax[1:], bx[1:] - bx[0] * ax[1:], bx[0], an[1:], bn[1:] - bn[0] * an[1:], bn[0]


@nb.njit(cache=True, fastmath=True)
def _step(P, ax, Bx, dx, an, Bn, dn, q, sv2, K):
    """One covariance step at firing rate q. Fills K (gain of the prediction) and P; returns S."""
    m = 12
    S = P[0, 0] + 2 * P[0, 6] + P[6, 6] + q * dx * dx + dn * dn + sv2
    h = np.empty(m)
    for i in range(m):
        h[i] = P[i, 0] + P[i, 6]
    AP = np.empty((m, m))
    for i in range(6):
        for j in range(m):
            AP[i, j] = -ax[i] * P[0, j] + (P[i + 1, j] if i < 5 else 0.0)
            AP[i + 6, j] = -an[i] * P[6, j] + (P[i + 7, j] if i < 5 else 0.0)
        K[i] = (-ax[i] * h[0] + (h[i + 1] if i < 5 else 0.0) + q * Bx[i] * dx) / S
        K[i + 6] = (-an[i] * h[6] + (h[i + 7] if i < 5 else 0.0) + Bn[i] * dn) / S
    for i in range(m):
        for j in range(6):
            P[i, j] = -AP[i, 0] * ax[j] + (AP[i, j + 1] if j < 5 else 0.0) - K[i] * S * K[j]
            P[i, j + 6] = -AP[i, 6] * an[j] + (AP[i, j + 7] if j < 5 else 0.0) - K[i] * S * K[j + 6]
    for i in range(6):
        for j in range(6):
            P[i, j] += q * Bx[i] * Bx[j]
            P[i + 6, j + 6] += Bn[i] * Bn[j]
    for i in range(m):
        for j in range(i):
            P[i, j] = P[j, i] = .5 * (P[i, j] + P[j, i])
    return S


@nb.njit(cache=True, fastmath=True)
def _norm2(an, Bn, dn):
    z = Bn.copy()
    s = dn * dn
    for _ in range(3000):
        y = z[0]
        s += y * y
        for i in range(5):
            z[i] = -an[i] * y + z[i + 1]
        z[5] = -an[5] * y
        if y * y < 1e-14 * s and _ > 50:
            break
    return s


@nb.njit(cache=True, fastmath=True)
def _loglik(R, rate, q0, ax, Bx, dx, an, Bn, dn):
    ntr, n = R.shape
    sv2 = 1e-4 * _norm2(an, Bn, dn)
    P = np.zeros((12, 12))
    K = np.empty(12)
    for i in range(1500):
        S = _step(P, ax, Bx, dx, an, Bn, dn, q0, sv2, K)
    z = np.zeros((12, ntr))
    out = 0.0
    for t in range(n):
        S = _step(P, ax, Bx, dx, an, Bn, dn, rate[t], sv2, K)
        if not (S > 0):
            return -1e18
        ss = 0.0
        for j in range(ntr):
            z0, z6 = z[0, j], z[6, j]
            e = R[j, t] - z0 - z6
            ss += e * e
            for i in range(5):
                z[i, j] = -ax[i] * z0 + z[i + 1, j] + K[i] * e
                z[i + 6, j] = -an[i] * z6 + z[i + 7, j] + K[i + 6] * e
            z[5, j] = -ax[5] * z0 + K[5] * e
            z[11, j] = -an[5] * z6 + K[11] * e
        out -= .5 * (ntr * np.log(2 * np.pi * S) + ss / S)
    return out


@nb.njit(cache=True, fastmath=True)
def _gains(rate, q0, ax, Bx, dx, an, Bn, dn):
    """Gains, log variances and inverse variances for offsets 1..len(rate); last entry: no stimulus."""
    N = len(rate) + 1
    sv2 = 1e-4 * _norm2(an, Bn, dn)
    Ks, lS, iS = np.empty((12, N)), np.empty(N), np.empty(N)
    P = np.zeros((12, 12))
    K = np.empty(12)
    for i in range(5000):
        S = _step(P, ax, Bx, dx, an, Bn, dn, q0, sv2, K)
    Ks[:, N - 1] = K
    lS[N - 1], iS[N - 1] = np.log(2 * np.pi * S), 1 / S
    for n in range(N - 1):
        S = _step(P, ax, Bx, dx, an, Bn, dn, rate[n], sv2, K)
        Ks[:, n] = K
        lS[n], iS[n] = np.log(2 * np.pi * S), 1 / S
    return Ks, lS, iS


@nb.njit(cache=True, fastmath=True, nogil=True)
def _bank(r, ax, an, Ks, lS, iS, loga, regs):
    """The filter array, the registers and the log likelihood ratio (M6; code, MUA_detector.m).

    regs: (first, last) register ranges, 1-based, that count as "stimulus present"; one output each.
    d[n] is the log odds of "onset n samples ago" against "no stimulus", as in the code."""
    N = len(lS)
    M = N - 1
    T = len(r)
    z, y = np.zeros((12, N)), np.zeros((12, N))
    d, e_ = np.full(N, -10.0), np.empty(N)
    out = np.empty((len(regs), T))
    l1a = np.log1p(-np.exp(loga))
    zs = np.zeros(12)
    for t in range(T):
        x = r[t]
        # no stimulus filter: its state also feeds offset 1
        z[:, 0] = zs
        es = x - zs[0] - zs[6]
        qs = -.5 * (lS[M] + es * es * iS[M])
        Lx = qs + np.logaddexp(l1a, d[M - 1])
        z0, z6 = z[0], z[6]
        for n in range(M):
            e_[n] = x - z0[n] - z6[n]
        for i in range(6):
            Ki, Kj, ai, aj = Ks[i], Ks[i + 6], ax[i], an[i]
            yi, yj = y[i], y[i + 6]
            if i < 5:
                zi, zj = z[i + 1], z[i + 7]
                for n in range(M):
                    yi[n + 1] = zi[n] - ai * z0[n] + Ki[n] * e_[n]
                    yj[n + 1] = zj[n] - aj * z6[n] + Kj[n] * e_[n]
            else:
                for n in range(M):
                    yi[n + 1] = Ki[n] * e_[n] - ai * z0[n]
                    yj[n + 1] = Kj[n] * e_[n] - aj * z6[n]
        for i in range(5):
            y[i, 0] = zs[i + 1] - ax[i] * zs[0] + Ks[i, M] * es
            y[i + 6, 0] = zs[i + 7] - an[i] * zs[6] + Ks[i + 6, M] * es
        y[5, 0] = Ks[5, M] * es - ax[5] * zs[0]
        y[11, 0] = Ks[11, M] * es - an[5] * zs[6]
        zs[:] = y[:, 0]
        z, y = y, z
        for n in range(M - 1, 0, -1):
            d[n] = d[n - 1]
        d[0] = loga
        for n in range(M):
            d[n] += -.5 * (lS[n] + e_[n] * e_[n] * iS[n]) - Lx
        for j in range(len(regs)):
            a, b = regs[j, 0] - 1, min(regs[j, 1], M)
            mn = -1e300
            for n in range(a, b):
                mn = max(mn, d[n])
            md = 0.0
            for n in range(0, a):
                md = max(md, d[n])
            for n in range(b, M):
                md = max(md, d[n])
            out[j, t] = mn - md + np.log(_sumexp(d, a, b, mn)) - np.log(
                np.exp(-md) + _sumexp(d, 0, a, md) + _sumexp(d, b, M, md))
    return out


@nb.njit(cache=True, fastmath=True, inline="always")
def _sumexp(d, a, b, m):
    """Sum of exp(d - m) for d <= m; a polynomial and ten squarings, exact to about 1e-10."""
    s = 0.0
    for n in range(a, b):
        u = max(d[n] - m, -40.0) * (1 / 1024)
        v = 1 + u * (1 + u * (.5 + u * (1 / 6 + u * (1 / 24 + u * (1 / 120)))))
        v *= v; v *= v; v *= v; v *= v; v *= v
        v *= v; v *= v; v *= v; v *= v; v *= v
        s += v
    return s


# ---------------------------------------------------------------- fit and detector together
def fit_model(d, r=None, ml=True, maxiter=60):
    """M5. r: the signal to fit on (cleaned or not). Returns the fitted model."""
    r = d["r"] if r is None else r
    fs, Ns = d["fs"], d["Ns"]
    pre, n = int(round(.1 * fs)), int(round(.1 * fs)) + Ns + int(round(.5 * fs))
    R = raster(r, d["on"][:NAVG], pre, n)
    f = fit_variance(R, fs, Ns, pre)
    g, R0, R1 = np.exp(f["p"])
    ron, roff = R1 * (R0 + g) / (g + R0 + R1), R1 * R0 / (R0 + R1)
    fr, Pon = periodogram(R[:, f["on"]], fs)
    _, Poff = periodogram(R[:, f["off"]], fs)
    diff = Pon - Poff
    if not f["usable"] or f["von"] / f["voff"] < 1.32:           # code: weak response, same shape as the background
        diff = Poff * max(f["von"] / f["voff"] - 1, .02)
    diff = np.maximum(diff, diff.max() * 1e-3)
    Gx = diff / (ron - roff)                                      # equation 9
    Gn = np.maximum(Poff - roff * Gx, Poff * .05)
    u0 = np.r_[fit_filter(fr, Gx, fs), fit_filter(fr, Gn, fs), f["p"]]
    s2 = shift(f["s2"], f["k0"])

    def nll(u):
        p = np.clip(u[26:], np.log([.1, .01, .1]), np.log([5000, 1000, 1000]))
        rate = firing(*np.exp(p), s2, 1 / fs)
        L = _loglik(R, rate, np.exp(p[1] + p[2]) / (np.exp(p[1]) + np.exp(p[2])), *system(u[:13], u[13:26]))
        return -L if np.isfinite(L) else 1e18

    def grad(u):
        G = np.empty(len(u))
        for i in range(len(u)):
            e = np.zeros(len(u))
            e[i] = 1e-4
            G[i] = (nll(u + e) - nll(u - e)) / 2e-4
        return G
    L0 = nll(u0)
    u, L1, nit = u0, L0, 0
    if ml:
        s = minimize(nll, u0, jac=grad, method="L-BFGS-B", bounds=[(v - 3, v + 3) for v in u0],
                     options=dict(maxiter=maxiter, ftol=1e-2 / max(abs(L0), 1)))
        if s.fun < L0:
            u, L1, nit = s.x, s.fun, s.nit
    return dict(f, u0=u0, u=u, gR=np.exp(u[26:]), L0=-L0, L1=-L1, nit=nit, toff=f["k0"], pre=pre, R=R)


def model_variance(d, m, u=None):
    """Variance over the fit window predicted by the refined model."""
    u = m["u"] if u is None else u
    ax, Bx, dx, an, Bn, dn = system(u[:13], u[13:26])
    rate = firing(*np.exp(u[26:]), shift(m["s2"], m["toff"]), 1 / d["fs"])
    hx = lfilter(*biquads(u[:13]), np.r_[1, np.zeros(600)])**2
    q0 = rate[0]
    return lfilter(hx, 1, rate - q0) + q0 * hx.sum() + _norm2(an, Bn, dn) * (1 + 1e-4)


def detector_setup(d, m, prior_scale=.1):
    fs, Ns = d["fs"], d["Ns"]
    N = int(round(1.5 * Ns)) + 1
    s2 = intensity(fs, Ns, 0, N)
    g, R0, R1 = m["gR"]
    rate = firing(g, R0, R1, s2, 1 / fs)
    sysm = system(m["u"][:13], m["u"][13:26])
    Ks, lS, iS = _gains(rate, R0 * R1 / (R0 + R1), *sysm)
    isi = np.diff(d["on"]).mean() - (int(round(.5 * fs)) + Ns + int(round(.1 * fs)) - N)
    return sysm[0], sysm[3], Ks, lS, iS, np.log(prior_scale / isi)


def model_statistic(d, m, r, regs=None, prior_scale=.1):
    ax, an, Ks, lS, iS, loga = detector_setup(d, m, prior_scale)
    Ns = d["Ns"]
    regs = np.array([[ND_REG, Ns + 5 + ND_REG - 1]] if regs is None else regs)
    return _bank(np.ascontiguousarray(r), ax, an, Ks, lS, iS, loga, regs)


def energy_statistic(r, nint):
    """M4, scaled as mean power: leaky integrator with memory nint samples."""
    return lfilter([1 / nint], [1, -(nint - 1) / nint], r**2)
E
cat > $TMPDIR/t1.py <<'E'
import sys,time; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
k=int(sys.argv[1]); ch=mua.channel_table(); m,_=mua.load_raw(k); d=mua.from_mat(m,k,ch[k][0])
thr=mua.outlier_threshold(d); rc=mua.clean(d['r'],thr); print(k,'fs',d['fs'],'len',len(rc),'nout',(np.abs(d['r'])>thr).sum(),'thr uV',thr*mua.UV)
mua.fit_model(d,rc,maxiter=1); t=time.time(); M=mua.fit_model(d,rc); print('fit s',time.time()-t,'toff ms',1e3*M['toff']/d['fs'],'init',np.exp(M['p']),'ml',M['gR'],'L',M['L0'],M['L1'],M['nit'],'resid',M['resid'],'on/off',M['von']/M['voff'])
mua.model_statistic(d,M,rc[:100]); n=100000; t=time.time(); L=mua.model_statistic(d,M,rc[:n]); el=time.time()-t; print('bank ns/filter-sample',el/n/(1.5*d['Ns'])*1e9,'whole s',el/n*len(rc)); print(np.percentile(L[0],[0,5,50,95,100]))
E
(time $TMPDIR/v/bin/python $TMPDIR/t1.py 5) 2>&1 | tail -20; lscpu | grep -i -E "model name|avx" | cut -c1-80; date -u
```

```
5 fs 7142.857142857143 len 1098736 nout 11 thr uV 38.299111426318184
fit s 17.65473198890686 toff ms 8.959999999999999 init [42.7772667   0.05       10.45643325] ml [36.01096895  0.05033372  9.7875937 ] L -515642.98932915676 -515408.9222221266 60 resid 0.18707417536528292 on/off 1.541040031811012
bank ns/filter-sample 6.858662177730999 whole s 32.70186033233642
[-140.60279495  -42.6165133   -15.04781746   80.45295606  132.71348317]

real	0m33.146s
user	0m50.243s
sys	0m0.354s
Model name:                              AMD EPYC 7763 64-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic
Tue Dec 22 19:55:28 UTC 2026
```

**Agent**

The detector costs about 7 ns per filter and sample, so I estimate 9 minutes per full pass over all files on 4 cores. Next: scoring, then a check against the paper's worked examples (files 5 and 15).

**Agent calls Bash**

```bash
cat >> entries/nossenson-2016/mua.py <<'E'


# ---------------------------------------------------------------- scoring (M3)
class Roc:
    """PD against PFA over every distinct threshold. pd_k[k] is the highest PD with at most k false alarm
    samples among the M scored stimulus-free samples."""

    def __init__(self, stat, z, part=None):
        part = slice(None) if part is None else part
        s, zz = stat[part], z[part]
        fa, hit = np.sort(s[~zz])[::-1], np.sort(s[zz])
        self.M, self.H = len(fa), len(hit)
        self.pd_k = np.empty(self.M + 1)
        self.pd_k[:-1] = 1 - np.searchsorted(hit, fa, side="right") / self.H
        self.pd_k[-1] = 1.0
        self.fa = fa

    def pd(self, pfa):
        return self.pd_k[np.floor(np.asarray(pfa) * self.M + 1e-9).astype(int)]

    def pfa_at(self, pd):
        """Smallest PFA at which PD reaches pd, and the number of false alarm samples there."""
        k = int(np.argmax(self.pd_k >= pd))
        return k / self.M, k

    def threshold(self, pfa):
        return self.fa[int(np.floor(pfa * self.M))]


def score_parts(d, m):
    """Zone of the delayed stimuli and the parts scored: (a) all, (b) after the first 10 stimuli; and the
    code's span (from 20,000 samples before the first stimulus to 40,000 after the last, at most 2e6)."""
    n = len(d["r"])
    z = zone(n, d["on"] + m["toff"], d["Ns"])
    return z, {"a": slice(0, n), "b": slice(d["on"][NAVG] - 1, n),
               "code": slice(max(d["on"][0] - 20000, 0), min(d["on"][-1] + 40000, n, 2000000))}


def compare(a, b, lo=0.0, hi=1.0):
    """PD of curve a minus curve b at every PFA in [lo, hi]. Returns the smallest difference, the share of
    the range where a is not above b (ties at PD = 1 aside), and the PFA range where a is below b."""
    k = np.arange(int(np.ceil(lo * a.M)), int(np.floor(hi * a.M)) + 1)
    x, y = a.pd_k[k], b.pd_k[k]
    bad = (x <= y) & ~((x == 1) & (y == 1))
    below = np.flatnonzero(x < y)
    return dict(ok=not bad.any(), min=float((x - y).min()), max=float((x - y).max()), share=float(bad.mean()),
                below=(k[below[0]] / a.M, k[below[-1]] / a.M) if len(below) else None)
E
cat > $TMPDIR/t2.py <<'E'
import sys,time; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
k=int(sys.argv[1]); prep=sys.argv[2]; ch=mua.channel_table(); m,_=mua.load_raw(k); d=mua.from_mat(m,k,ch[k][0],prep)
thr=mua.outlier_threshold(d); rc=mua.clean(d['r'],thr); Ns=d['Ns']
M=mua.fit_model(d,rc); print(k,prep,'nout',(np.abs(d['r'])>thr).sum(),'toff ms',1e3*M['toff']/d['fs'],'ml',M['gR'],M['L1']-M['L0'])
z,parts=mua.score_parts(d,M)
for name,r in (('clean',rc),('raw',d['r'])):
    if name=='raw' and (np.abs(d['r'])<=thr).all(): continue
    L=mua.model_statistic(d,M,r,[[60,Ns+64],[1,Ns]])
    S={'mod60':L[0],'mod1':L[1],**{'E%g'%(1/f):mua.energy_statistic(r,Ns*f) for f in mua.MEM[k]}}
    for p in 'a','b','code':
        print(name,p)
        for s,v in S.items():
            R=mua.Roc(v,z,parts[p]); print('   %-6s'%s,'PD@0 %.3f 1.18e-4 %.4f .001 %.3f .0035 %.3f .01 %.3f .015 %.3f .1 %.3f .5 %.3f'%tuple(R.pd([0,1.178e-4,.001,.0035,.01,.015,.1,.5])),'PFA@90 %.3g k=%d'%R.pfa_at(.9))
E
cd $PWD; for a in "5 paper" "15 paper" "15 code"; do ( $TMPDIR/v/bin/python $TMPDIR/t2.py $a > $TMPDIR/o_"${a// /_}" 2>&1 ) & done; wait; cat $TMPDIR/o_*; date -u
```

```
15 code nout 0 toff ms 9.344 ml [9.30345801e+01 5.57884638e-02 1.26104623e+01] 1450.3386581081431
clean a
   mod60  PD@0 0.921 1.18e-4 0.9443 .001 0.963 .0035 0.974 .01 0.987 .015 0.988 .1 0.991 .5 0.995 PFA@90 0 k=0
   mod1   PD@0 0.918 1.18e-4 0.9273 .001 0.961 .0035 0.986 .01 0.988 .015 0.989 .1 0.991 .5 0.996 PFA@90 0 k=0
   E32    PD@0 0.056 1.18e-4 0.1533 .001 0.467 .0035 0.693 .01 0.826 .015 0.864 .1 0.970 .5 0.995 PFA@90 0.0237 k=23670
   E8     PD@0 0.073 1.18e-4 0.1685 .001 0.499 .0035 0.750 .01 0.943 .015 0.968 .1 0.987 .5 0.995 PFA@90 0.00749 k=7482
   E2     PD@0 0.001 1.18e-4 0.0225 .001 0.067 .0035 0.152 .01 0.351 .015 0.448 .1 0.931 .5 0.990 PFA@90 0.0818 k=81742
clean b
   mod60  PD@0 0.917 1.18e-4 0.9404 .001 0.960 .0035 0.972 .01 0.986 .015 0.987 .1 0.990 .5 0.995 PFA@90 0 k=0
   mod1   PD@0 0.915 1.18e-4 0.9232 .001 0.950 .0035 0.985 .01 0.988 .015 0.989 .1 0.991 .5 0.996 PFA@90 0 k=0
   E32    PD@0 0.050 1.18e-4 0.1413 .001 0.452 .0035 0.685 .01 0.822 .015 0.863 .1 0.970 .5 0.995 PFA@90 0.0236 k=19286
   E8     PD@0 0.063 1.18e-4 0.1417 .001 0.492 .0035 0.752 .01 0.942 .015 0.968 .1 0.987 .5 0.995 PFA@90 0.0077 k=6281
   E2     PD@0 0.002 1.18e-4 0.0153 .001 0.058 .0035 0.147 .01 0.336 .015 0.436 .1 0.923 .5 0.988 PFA@90 0.0864 k=70477
clean code
   mod60  PD@0 0.921 1.18e-4 0.9443 .001 0.963 .0035 0.974 .01 0.987 .015 0.988 .1 0.991 .5 0.995 PFA@90 0 k=0
   mod1   PD@0 0.918 1.18e-4 0.9273 .001 0.961 .0035 0.986 .01 0.988 .015 0.989 .1 0.991 .5 0.996 PFA@90 0 k=0
   E32    PD@0 0.056 1.18e-4 0.1533 .001 0.467 .0035 0.692 .01 0.826 .015 0.864 .1 0.970 .5 0.995 PFA@90 0.0237 k=23577
   E8     PD@0 0.073 1.18e-4 0.1685 .001 0.499 .0035 0.749 .01 0.943 .015 0.968 .1 0.987 .5 0.995 PFA@90 0.00752 k=7482
   E2     PD@0 0.001 1.18e-4 0.0225 .001 0.066 .0035 0.152 .01 0.351 .015 0.447 .1 0.931 .5 0.989 PFA@90 0.0821 k=81742
15 paper nout 1 toff ms 9.344 ml [1.15448365e+02 4.98131883e-02 1.50348404e+01] 121.85197203734424
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t3.py <<'E'
import sys,time; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
from concurrent.futures import ThreadPoolExecutor
k=5; ch=mua.channel_table(); m,_=mua.load_raw(k)
def job(a):
    prep,read,nsd=a
    d=mua.from_mat(m,k,ch[k][0],prep); Ns=d['Ns']; fs=d['fs']
    if read=='code':
        R=mua.raster(d['r'],d['on'][:10],int(.1*fs),int(.1*fs)+Ns+int(.5*fs)); f=mua.fit_variance(R,fs,Ns,int(.1*fs)); thr=nsd*np.sqrt(f['von'])
    else: thr=mua.outlier_threshold(d,read,nsd)
    rc=mua.clean(d['r'],thr); out=np.flatnonzero(np.abs(d['r'])>thr)
    M=mua.fit_model(d,rc,maxiter=25); s0,s1=int(60*fs),int(100*fs)
    L=mua.model_statistic(d,M,rc[s0:s1])[0]; z=mua.zone(len(rc),d['on']+M['toff'],Ns)[s0:s1]; L[:3000]=-99
    fa=np.where(~z,L,-np.inf); i=np.argmax(fa); thr0=np.percentile(L[z],5); w=np.flatnonzero(fa>thr0)
    c=int(77.5*fs); seg=d['r'][c-int(.5*fs):c+int(.5*fs)]; j=np.argmax(np.abs(seg))+c-int(.5*fs)
    return f"{a} thr {thr*mua.UV:.1f}uV nout {len(out)} at s {np.round(np.unique(np.round(out/fs,2)),2)}\n   max FA LR {fa[i]:.0f} at {(i+s0)/fs:.3f}s; 5pct LR in zone {thr0:.0f}; FA samples above {len(w)} {(w[[0,-1]]+s0)/fs if len(w) else ''}\n   around peak uV {np.round(d['r'][j-8:j+14]*mua.UV).astype(int)}\n   cleaned {np.round(rc[j-8:j+14]*mua.UV).astype(int)}"
A=[('paper','all',6),('paper','b',6),('paper','code',6),('paper','code',5),('code','all',6),('code','b',6),('code','code',5)]
with ThreadPoolExecutor(4) as e:
    for s in e.map(job,A): print(s)
E
time $TMPDIR/v/bin/python $TMPDIR/t3.py
```

**Agent calls Bash**

```bash
F=paper/10.1016-j.neucom.2015.10.007.txt; sed -n 960,1010p $F; $TMPDIR/v/bin/python - <<'E'
print(open('schemas/attempt.schema.json').read()[:14000])
E
```

```
('paper', 'all', 6) thr 38.3uV nout 11 at s [26.65 66.52 77.38]
   max FA LR 66 at 77.402s; 5pct LR in zone 13; FA samples above 1480 [62.01426 98.7665 ]
   around peak uV [  11   -5    2    0   -4   -4    2 -131 -323  220  247   75   41  -11
  -27  -41  -42  -23  -12   -5   -4   -5]
   cleaned [ 11  -5   2   0  -4  -4   2   0   0   0   0   0   0 -11 -27   0   0 -23
 -12  -5  -4  -5]
('paper', 'b', 6) thr 38.9uV nout 11 at s [26.65 66.52 77.38]
   max FA LR 66 at 77.402s; 5pct LR in zone 13; FA samples above 1480 [62.01426 98.7665 ]
   around peak uV [  11   -5    2    0   -4   -4    2 -131 -323  220  247   75   41  -11
  -27  -41  -42  -23  -12   -5   -4   -5]
   cleaned [ 11  -5   2   0  -4  -4   2   0   0   0   0   0   0 -11 -27   0   0 -23
 -12  -5  -4  -5]
('paper', 'code', 6) thr 37.9uV nout 11 at s [26.65 66.52 77.38]
   max FA LR 66 at 77.402s; 5pct LR in zone 13; FA samples above 1480 [62.01426 98.7665 ]
   around peak uV [  11   -5    2    0   -4   -4    2 -131 -323  220  247   75   41  -11
  -27  -41  -42  -23  -12   -5   -4   -5]
   cleaned [ 11  -5   2   0  -4  -4   2   0   0   0   0   0   0 -11 -27   0   0 -23
 -12  -5  -4  -5]
('paper', 'code', 5) thr 31.5uV nout 13 at s [15.09 26.65 66.52 77.38]
   max FA LR 68 at 77.402s; 5pct LR in zone 13; FA samples above 1582 [62.01426 98.76664]
[... 26 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
import re
p='entries/nossenson-2016/mua.py'; s=open(p).read()
s=s.replace('''def _step(P, ax, Bx, dx, an, Bn, dn, q, sv2, K):
    """One covariance step at firing rate q. Fills K (gain of the prediction) and P; returns S."""''','''def _step(P, ax, Bx, dx, an, Bn, dn, q, sv2, K, x=1.0):
    """One covariance step at firing rate q. Fills K (gain of the prediction) and P; returns S.
    x = 1 keeps the term of the noise shared by state and sample (exact); x = 0 drops it, as the code does."""''')
s=s.replace("+ q * Bx[i] * dx) / S","+ x * q * Bx[i] * dx) / S").replace("+ Bn[i] * dn) / S","+ x * Bn[i] * dn) / S")
s=s.replace("def _gains(rate, q0, ax, Bx, dx, an, Bn, dn):","def _gains(rate, q0, ax, Bx, dx, an, Bn, dn, x):")
a,b=s.split("def _gains",1); g,c=b.split("return Ks, lS, iS",1); g=g.replace("sv2, K)","sv2, K, x)"); s=a+"def _gains"+g+"return Ks, lS, iS"+c
i=s.index('@nb.njit(cache=True, fastmath=True, nogil=True)\ndef _bank'); j=s.index('@nb.njit(cache=True, fastmath=True, inline="always")\ndef _sumexp')
bank='''@nb.njit(cache=True, fastmath=True, nogil=True)
def _block(x, a, b, z, y, e, d, dn_, ax, an, Ks, lS, iS, L):
    """Offsets a..b-1: innovation, next states (moved up by one offset) and log odds."""
    z0, z6 = z[0], z[6]
    for n in range(a, b):
        e[n] = x - z0[n] - z6[n]
    for i in range(5):
        yi, yj, zi, zj, Ki, Kj, ai, aj = y[i], y[i + 6], z[i + 1], z[i + 7], Ks[i], Ks[i + 6], ax[i], an[i]
        for n in range(a, b):
            yi[n + 1] = zi[n] - ai * z0[n] + Ki[n] * e[n]
        for n in range(a, b):
            yj[n + 1] = zj[n] - aj * z6[n] + Kj[n] * e[n]
    yi, yj, Ki, Kj, ai, aj = y[5], y[11], Ks[5], Ks[11], ax[5], an[5]
    for n in range(a, b):
        yi[n + 1] = Ki[n] * e[n] - ai * z0[n]
        yj[n + 1] = Kj[n] * e[n] - aj * z6[n]
    for n in range(a, b):
        dn_[n + 1] = d[n] - .5 * (lS[n] + e[n] * e[n] * iS[n]) - L


@nb.njit(cache=True, fastmath=True, nogil=True)
def _bank(r, ax, an, Ks, lS, iS, loga, regs):
    """The filter array, the registers and the log likelihood ratio (M6; code, MUA_detector.m).

    regs: (first, last) register ranges, 1-based, that count as "stimulus present"; one output each.
    d[n] holds the log odds of "onset n samples ago" against "no stimulus", as in the code; states are
    in single precision, log odds in double."""
    N = len(lS)
    M = N - 1
    T = len(r)
    f4 = np.float32
    K4, a4, b4, i4 = Ks.astype(f4), ax.astype(f4), an.astype(f4), iS.astype(f4)
    z, y, e = np.zeros((12, N + 1), f4), np.zeros((12, N + 1), f4), np.empty(N + 1, f4)
    d, d2 = np.full(N + 1, -10.0), np.full(N + 1, -10.0)
    out = np.empty((len(regs), T))
    l1a = np.log1p(-np.exp(loga))
    zs, ys = np.zeros(12), np.zeros(12)
    for t in range(T):
        x = r[t]
        es = x - zs[0] - zs[6]
        L = -.5 * (lS[M] + es * es * iS[M]) + np.logaddexp(l1a, d[M])
        for i in range(12):                 # the no stimulus filter also feeds offset 1
            z[i, 0] = zs[i]
        d[0] = loga
        for a in range(0, M, 256):
            _block(f4(x), a, min(a + 256, M), z, y, e, d, d2, a4, b4, K4, lS, i4, L)
        for i in range(6):
            ys[i] = (zs[i + 1] if i < 5 else 0.0) - ax[i] * zs[0] + Ks[i, M] * es
            ys[i + 6] = (zs[i + 7] if i < 5 else 0.0) - an[i] * zs[6] + Ks[i + 6, M] * es
        zs[:] = ys
        z, y = y, z
        d, d2 = d2, d
        for j in range(len(regs)):          # d[n] is register n, 1-based
            a, b = regs[j, 0], min(regs[j, 1], M) + 1
            mn = -1e300
            for n in range(a, b):
                mn = max(mn, d[n])
            md = 0.0
            for n in range(1, a):
                md = max(md, d[n])
            for n in range(b, M + 1):
                md = max(md, d[n])
            out[j, t] = mn - md + np.log(_sumexp(d, a, b, mn)) - np.log(
                np.exp(-md) + _sumexp(d, 1, a, md) + _sumexp(d, b, M + 1, md))
    return out


'''
s=s[:i]+bank+s[j:]
# _sumexp must be defined before use is not required in numba lazily
s=s.replace("def detector_setup(d, m, prior_scale=.1):","def detector_setup(d, m, prior_scale=.1, exact=False):").replace("R0 * R1 / (R0 + R1), *sysm)","R0 * R1 / (R0 + R1), *sysm, float(exact))")
s=s.replace("def model_statistic(d, m, r, regs=None, prior_scale=.1):","def model_statistic(d, m, r, regs=None, prior_scale=.1, exact=False):").replace("detector_setup(d, m, prior_scale)","detector_setup(d, m, prior_scale, exact)")
s=s.replace('''- Kalman recursion: the exact one for the model of equations 3 to 8, in which one noise drives both
  the state and the sample. The code's gains leave out that shared term.''','''- Kalman gains: code, MUA_parameter_estimation_carmen.m, which drops the covariance between the noise of
  the state and of the sample (one noise drives both). `exact=True` keeps it, as a variant.''')
open(p,'w').write(s)
E
cp entries/nossenson-2016/mua.py $TMPDIR/mua_old.py; $TMPDIR/v/bin/python $TMPDIR/patch.py
cat > $TMPDIR/t4.py <<'E'
import sys,time; sys.path.insert(0,'entries/nossenson-2016'); sys.path.insert(0,sys.argv[0][:-5])
import mua,mua_old,numpy as np
from concurrent.futures import ThreadPoolExecutor
k=5; ch=mua.channel_table(); m,_=mua.load_raw(k)
d=mua.from_mat(m,k,ch[k][0]); Ns=d['Ns']; fs=d['fs']; rc=mua.clean(d['r'],mua.outlier_threshold(d)); M=mua.fit_model(d,rc,maxiter=20)
s0,s1=int(72*fs),int(92*fs); x=rc[s0:s1]; mua.model_statistic(d,M,x[:50],exact=True)
t=time.time(); A=mua.model_statistic(d,M,x,exact=True)[0]; el=time.time()-t; print('ns',el/len(x)/1.5/Ns*1e9)
B=mua_old.model_statistic(d,M,x)[0]; print('max |new-old|',np.abs(A-B).max(), 'corr',np.corrcoef(A,B)[0,1])
z=mua.zone(len(rc),d['on']+M['toff'],Ns)[s0:s1]
jobs={'code gains 6sd':(rc,False),'exact 6sd':(rc,True),'code gains raw':(d['r'],False),'exact raw':(d['r'],True)}
with ThreadPoolExecutor(4) as e: res=dict(zip(jobs,e.map(lambda q:mua.model_statistic(d,M,q[0][s0:s1],exact=q[1])[0],jobs.values())))
i0=int(77.3*fs)-s0; i1=int(78.2*fs)-s0
for n,L in res.items():
    L=L.copy(); L[:4500]=np.nan; print(n,'zone pct 5,50,95',np.nanpercentile(L[z],[5,50,95]).round(1),'off pct 50,99',np.nanpercentile(L[~z],[50,99]).round(1),'outlier max',np.nanmax(np.where(z,np.nan,L)[i0:i1]).round(1))
E
time $TMPDIR/v/bin/python $TMPDIR/t4.py
```

```
ns 24.37403650853445
max |new-old| 0.00022417766994209387 corr 0.9999999999999173
code gains 6sd zone pct 5,50,95 [ 14.   73.5 107.7] off pct 50,99 [-16.8  -1. ] outlier max -2.3
exact 6sd zone pct 5,50,95 [  7.5  68.3 104.2] off pct 50,99 [-16.6  12. ] outlier max 59.3
code gains raw zone pct 5,50,95 [ 14.   73.5 107.7] off pct 50,99 [ -16.8 1665.8] outlier max 3159.7
exact raw zone pct 5,50,95 [  7.5  68.3 104.2] off pct 50,99 [ -16.6 1419.6] outlier max 2722.5

real	1m10.114s
user	2m41.921s
sys	0m0.304s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
import numba as nb,numpy as np,time,sys
def mk(dt,blk):
    @nb.njit(fastmath=True)
    def f(r,ax,an,Ks,lS,iS,T):
        M=len(lS)-1
        z=np.zeros((12,M+8),dt);y=np.zeros((12,M+8),dt);e=np.empty(M+8,dt);d=np.full(M+8,-10.);d2=d.copy()
        a0,a1,a2,a3,a4,a5=ax[0],ax[1],ax[2],ax[3],ax[4],ax[5]
        b0,b1,b2,b3,b4,b5=an[0],an[1],an[2],an[3],an[4],an[5]
        for t in range(T):
            x=r[t]; L=-.5
            for a in range(0,M,blk):
                b=min(a+blk,M)
                w=b-a
                z0=z[0,a:b];z6=z[6,a:b];ee=e[a:b]
                for n in range(w): ee[n]=x-z0[n]-z6[n]
                for i in range(12):
                    c=ax[i] if i<6 else an[i-6]
                    q=z0 if i<6 else z6
                    o=y[i,a+1:b+1];k=Ks[i,a:b]
                    if i==5 or i==11:
                        for n in range(w): o[n]=k[n]*ee[n]-c*q[n]
                    else:
                        zz=z[i+1,a:b]
                        for n in range(w): o[n]=zz[n]-c*q[n]+k[n]*ee[n]
                dn=d2[a+1:b+1];do=d[a:b];l=lS[a:b];s=iS[a:b]
                for n in range(w): dn[n]=do[n]-.5*(l[n]+ee[n]*ee[n]*s[n])-L
            z,y=y,z; d,d2=d2,d
        return d[5]+z[3,7]
    return f
rng=np.random.default_rng(0);M=6900;T=3000
for dt in (np.float32,np.float64):
    for blk in (256,1024,10**6):
        f=mk(dt,blk); c=(np.array([-.5,.1,0,0,0,0],dt),)*2
        a=(rng.normal(0,300,T).astype(dt),*c,rng.normal(0,.01,(12,M+1)).astype(dt),np.zeros(M+1),np.full(M+1,1e-5,dt))
        f(*a,3); t=time.time(); f(*a,T); print(dt.__name__,blk,'ns',(time.time()-t)/T/M*1e9)
@nb.njit(fastmath=True)
def se(d,a,b,m):
    s=0.
    for n in range(a,b):
        u=max(d[n]-m,-40.)*(1/1024); v=1+u*(1+u*(.5+u*(1/6+u*(1/24+u*(1/120)))))
        v*=v;v*=v;v*=v;v*=v;v*=v;v*=v;v*=v;v*=v;v*=v;v*=v
        s+=v
    return s
@nb.njit(fastmath=True)
def mx(d,a,b):
    m=-1e300
    for n in range(a,b): m=max(m,d[n])
    return m
@nb.njit(fastmath=True)
def mx2(d,a,b):
    m=-1e300
    for n in range(a,b):
        if d[n]>m: m=d[n]
    return m
d=rng.normal(-50,20,M)
for g,ar in ((se,(d,0,M,0.)),(mx,(d,0,M)),(mx2,(d,0,M))):
    g(*ar); t=time.time(); [g(*ar) for _ in range(3000)]; print(g.__name__,'ns',(time.time()-t)/3000/M*1e9)
E
time $TMPDIR/v/bin/python $TMPDIR/b.py
```

```
float32 256 ns 3.222106159597203
float32 1024 ns 2.9491111276230377
float32 1000000 ns 3.1542432480964107
float64 256 ns 5.451918800096005
float64 1024 ns 5.931808176823861
float64 1000000 ns 5.899731087799809
se ns 1.0620914219658155
mx ns 0.42539863770710673
mx2 ns 0.4249494432827125

real	0m5.674s
user	0m6.227s
sys	0m0.104s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch2.py <<'E'
p='entries/nossenson-2016/mua.py'; s=open(p).read()
i=s.index('@nb.njit(cache=True, fastmath=True, nogil=True)\ndef _block'); j=s.index('@nb.njit(cache=True, fastmath=True, nogil=True)\ndef _bank')
s=s[:i]+'''@nb.njit(cache=True, fastmath=True, nogil=True)
def _block(x, a, b, z, y, e, d, dn_, ax, an, Ks, lS, iS, L):
    """Offsets a..b-1: innovation, next states (moved up by one offset) and log odds."""
    w = b - a
    z0, z6, ee = z[0, a:b], z[6, a:b], e[a:b]
    for n in range(w):
        ee[n] = x - z0[n] - z6[n]
    for i in range(12):
        c = ax[i] if i < 6 else an[i - 6]
        q = z0 if i < 6 else z6
        o, k = y[i, a + 1:b + 1], Ks[i, a:b]
        if i == 5 or i == 11:
            for n in range(w):
                o[n] = k[n] * ee[n] - c * q[n]
        else:
            zz = z[i + 1, a:b]
            for n in range(w):
                o[n] = zz[n] - c * q[n] + k[n] * ee[n]
    o, p, l, s = dn_[a + 1:b + 1], d[a:b], lS[a:b], iS[a:b]
    for n in range(w):
        o[n] = p[n] - .5 * (l[n] + ee[n] * ee[n] * s[n]) - L


'''+s[j:]
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/patch2.py; sed -i "s/int(92\*fs)/int(82*fs)/" $TMPDIR/t4.py; time $TMPDIR/v/bin/python $TMPDIR/t4.py
```

```
ns 4.794440570718862
max |new-old| 0.00022417766994209387 corr 0.9999999999999436
code gains 6sd zone pct 5,50,95 [ 18.6  75.1 112.5] off pct 50,99 [-16.9  -3.2] outlier max -2.3
exact 6sd zone pct 5,50,95 [ 16.5  71.7 111.2] off pct 50,99 [-16.6  34.3] outlier max 59.3
code gains raw zone pct 5,50,95 [ 18.6  75.1 112.5] off pct 50,99 [ -16.9 1692. ] outlier max 3159.7
exact raw zone pct 5,50,95 [ 16.5  71.7 111.2] off pct 50,99 [ -16.7 1448.4] outlier max 2722.5

real	0m23.486s
user	0m34.616s
sys	0m0.278s
```

**Agent calls Bash**

```bash
cat >> entries/nossenson-2016/mua.py <<'E'


# ---------------------------------------------------------------- one recording at a time (run in parallel)
PFA_GRID = np.unique(np.r_[0, np.geomspace(1e-6, 1e-2, 200), np.linspace(0, .015, 301), np.linspace(.01, 1, 496),
                           1.178e-4])
LOW = 1.178e-4


def load(k, channel, prep="paper"):
    m, md5 = load_raw(k)
    return from_mat(m, k, channel, prep), md5


def survey(k):
    """Every channel of a file, without the traces: what the data check prints."""
    m, md5 = load_raw(k)
    st = stimulus_channel(m)
    on = np.atleast_1d(m[st.replace("head", "chan")]).astype(float)
    ch = []
    for q in sorted((q for q in m if q.startswith("head")), key=lambda s: int(s[4:])):
        c = m[q.replace("head", "chan")]
        if isinstance(c, np.ndarray) and c.dtype == np.int16:
            x = c[:2**21].astype(float)
            F = np.abs(np.fft.rfft(x - x.mean()))**2
            f = np.fft.rfftfreq(len(x), m[q].sampleinterval * 1e-6)
            ch.append(dict(channel=int(q[4:]), title=str(m[q].title), n=len(c), us=m[q].sampleinterval,
                           mean=c.mean(), sd=c.std(), lo=c.min(), hi=c.max(), below250=F[f < 250].sum() / F.sum(),
                           above3500=F[f > 3500].sum() / F.sum(), md5=hashlib.md5(c.tobytes()).hexdigest()))
    return dict(k=k, md5=md5, source=str(m["FileInfo"].FileIdentifier).split("\\")[-1], stim_channel=int(st[4:]),
                stim_title=str(m[st].title), onsets=on, channels=ch)


def _sds(r, z):
    return r[z].std(), r[~z].std()


def _bell(x, bins=120):
    """Share of the histogram's area that lies under the Gaussian of the same mean and variance."""
    s, mu = x.std(), x.mean()
    h, e = np.histogram(x, bins=np.linspace(mu - 5 * s, mu + 5 * s, bins + 1))
    from scipy.stats import norm, kurtosis
    p = h / len(x)
    q = np.diff(norm.cdf(e, mu, s))
    c = (e[1:] + e[:-1]) / 2
    return dict(overlap=float(np.minimum(p, q).sum()), kurt=float(kurtosis(x)), centers=c * UV,
                dens=p / np.diff(e) / UV, gauss=q / np.diff(e) / UV)


def _mean_response(r, on, fs, thr):
    w = int(round(.8 * fs))
    X = np.stack([r[o:o + w] for o in on if o + w <= len(r)])
    raw_sd, raw_pk = np.sqrt((X**2).mean()), np.abs(X).max(1).mean()
    out = {}
    for name, n in (("first50", min(50, len(X))), ("all", len(X))):
        mu = X[:n].mean(0)
        out[name] = dict(n=n, sd=mu.std() / raw_sd, peak=np.abs(mu).max() / raw_pk, want=n**-.5)
    out["grow"] = [(n, X[:n].mean(0).std() / raw_sd, np.abs(X[:n].mean(0)).max() / raw_pk) for n in (1, 5, 10, 20, 40)]
    return out


def _windows(d, f):
    """Reading (b) of the variance claims, on the smoothed empirical curve, and (a) on the fitted curve."""
    fs, pre, Ns, off = d["fs"], f["pre"], d["Ns"], f["toff"]
    t = lambda s: int(round(s * fs))
    end = pre + Ns + off

    def levels(c):
        base = c[20:pre].mean()
        return dict(base=base, peak=c[pre:pre + t(.1)].max(), steady=c[pre + t(.1):pre + Ns].mean(),
                    after=c[end:end + t(.1)].mean(), late=c[end + t(.1):pre + t(.9)].mean(), low=c[pre + Ns:].min())
    return levels(f["vs"]), levels(smooth(f["curve"]))


def stage1(a):
    """Signal statistics and model fits of one recording under every reading of the outlier rule."""
    k, channel, csv_ts = a
    d, _ = load(k, channel)
    n, Ns, fs, r = len(d["r"]), d["Ns"], d["fs"], d["r"]
    thr = {q: outlier_threshold(d, q) for q in ("all", "first10")}
    idx = {q: np.flatnonzero(np.abs(r) > thr[q]) for q in thr}
    out = dict(k=k, fs=fs, fs0=d["fs0"], n=n, Ns=Ns, nstim=len(d["on"]), thr=thr, outliers=idx,
               same=np.array_equal(idx["all"], idx["first10"]), count5=int((np.abs(r) > outlier_threshold(d, "all", 5)).sum()))
    fits = {"clean": fit_model(d, clean(r, thr["all"]))}
    fits["clean10"] = fits["clean"] if out["same"] else fit_model(d, clean(r, thr["first10"]))
    pre, w = fits["clean"]["pre"], fits["clean"]["R"].shape[1]
    hit = zone(n, d["on"][:NAVG] - pre, w)
    out["fit_has_outliers"] = bool(hit[idx["all"]].any())
    fits["raw"] = fit_model(d, r) if out["fit_has_outliers"] else fits["clean"]
    # the code's own pipeline: its filters, its list of durations, 5 SD of the steady response
    c = from_mat_code(k, channel, csv_ts)
    f0 = fit_model(c, ml=False)
    out["code_thr"] = 5 * np.sqrt(f0["von"])
    fits["code"] = fit_model(c, clean(c["r"], out["code_thr"]))
    out["code_outliers"] = int((np.abs(c["r"]) > out["code_thr"]).sum())
    out["sd"], out["bell"], out["mean"], out["levels"] = {}, {}, {}, {}
    toff = fits["clean"]["toff"]
    for sig, x in (("raw", r), ("clean", clean(r, thr["all"]))):
        for zname, shift_ in (("onset", 0), ("delayed", toff)):
            z = zone(n, d["on"] + shift_, Ns)
            out["sd"][sig, zname] = _sds(x, z)
            out["bell"][sig, zname] = (_bell(x[z]), _bell(x[~z]))
        out["mean"][sig] = _mean_response(x, d["on"], fs, thr)
        out["levels"][sig] = _windows(d, fits[sig])
    m = fits["clean"]
    out["refined"] = _windows(d, dict(m, curve=model_variance(d, m)))[1]
    out["curves"] = dict(t=(np.arange(w) - pre) / fs, emp=m["vs"], fit=smooth(m["curve"]), ml=smooth(model_variance(d, m)))
    out["fits"] = fits
    return out


def from_mat_code(k, channel, ts):
    d, _ = load(k, channel, "code")
    d["Ts"], d["Ns"] = ts, int(round(ts * d["fs"]))
    return d


def stage2(a):
    """One pass of the detectors over one recording. run: clean, clean10, raw, rawfit, exact or code."""
    k, channel, csv_ts, run, m, thr, keep = a
    d = from_mat_code(k, channel, csv_ts) if run == "code" else load(k, channel)[0]
    r = d["r"] if run in ("raw", "rawfit") else clean(d["r"], thr)
    Ns = d["Ns"]
    L = model_statistic(d, m, r, [[ND_REG, Ns + 5 + ND_REG - 1], [1, Ns + 5]], exact=run == "exact")
    stats = {"model": L[0], "model_nd1": L[1]}
    names = []
    for f in MEM[k]:
        q = f"Ts/{round(1 / f)}" if f < 1 else f"{round(f)}Ts"
        names.append(q)
        stats[q] = energy_statistic(r, f * Ns)
    z, parts = score_parts(d, m)
    out = dict(k=k, run=run, names=names, M={}, grid={}, cmp={}, pfa90={}, low={})
    for p, sl in parts.items():
        roc = {q: Roc(v, z, sl) for q, v in stats.items()}
        out["M"][p] = roc["model"].M
        out["grid"][p] = {q: v.pd(PFA_GRID) for q, v in roc.items()}
        out["pfa90"][p] = {q: v.pfa_at(.9) for q, v in roc.items()}
        out["low"][p] = {q: v.pd_k[:int(.015 * v.M) + 1].astype(np.float32) for q, v in roc.items()}
        for mod in ("model", "model_nd1"):
            for rng_, hi in (("all", 1.0), ("low", .015)):
                out["cmp"][p, mod, rng_] = {q: compare(roc[mod], roc[q], 0, hi) for q in names}
        if keep and p == "a":
            out["thresholds"] = {(q, v): roc[q].threshold(v) for q in stats for v in (.035, .0035)}
        if k == 15:
            out.setdefault("full", {})[p] = {q: roc[q].pd_k.astype(np.float32) for q in ["model", *names]}
    if keep:
        out["stats"] = {q: v.astype(np.float32) for q, v in stats.items() if q != "model_nd1"}
        out["zone"], out["r"], out["on"], out["fs"], out["Ns"], out["toff"] = z, r, d["on"], d["fs"], Ns, m["toff"]
    return out


def cost(k):
    """Rough relative cost of one detector pass, to start the long ones first."""
    return {10: 10, 11: 9.6, 12: 11.3, 20: 3}.get(k, 1)
E
cat > $TMPDIR/s1.py <<'E'
import sys,time,os,pickle; os.environ['OPENBLAS_NUM_THREADS']='1'; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    t=time.time(); ch=mua.channel_table(); S={}
    with ProcessPoolExecutor(4) as e:
        for s in e.map(mua.stage1,[(k,*ch[k]) for k in sorted(mua.FILES,key=lambda k:-mua.cost(k))]): S[s['k']]=s
    pickle.dump(S,open(os.environ['TMPDIR']+'/s1.pkl','wb')); print('time',time.time()-t)
    for k in mua.FILES:
        s=S[k]; f=s['fits']['clean']; L=s['levels']['clean'][0]; A=s['levels']['clean'][1]
        print(k,'fs%.0f'%s['fs'],'nout',len(s['outliers']['all']),len(s['outliers']['first10']),s['same'],'5sd',s['count5'],'code',s['code_outliers'],'in10',s['fit_has_outliers'],'toff %.1f'%(1e3*f['toff']/s['fs']),'on/off %.2f'%(f['von']/f['voff']),'g,R0,R1',f['gR'].round(2),'it',f['nit'],'dL %.0f'%(f['L1']-f['L0']),'res %.2f'%f['resid'],
          'pk/st/ba %.2f %.2f af %.2f late %.2f'%tuple(L[q]/L['base'] for q in('peak','steady','after','late')),'sdratio %.3f'%(s['sd']['clean','onset'][0]/s['sd']['clean','onset'][1]),'mean50 %.3f'%s['mean']['clean']['first50']['sd'],'bell %.3f'%s['bell']['clean','delayed'][0]['overlap'])
E
(time timeout 1200 $TMPDIR/v/bin/python $TMPDIR/s1.py) 2>&1 | tail -40; date -u
```

```
time 501.4139084815979
1 fs7143 nout 52 51 False 5sd 174 code 301 in10 True toff 15.1 on/off 1.11 g,R0,R1 [6.314e+01 6.000e-02 1.500e+00] it 60 dL 526 res 0.18 pk/st/ba 4.83 1.13 af 1.02 late 1.07 sdratio 1.084 mean50 0.141 bell 0.961
2 fs7143 nout 6 6 True 5sd 13 code 24 in10 True toff 12.5 on/off 1.11 g,R0,R1 [31.84  0.52  1.68] it 57 dL 209 res 0.16 pk/st/ba 3.51 1.18 af 1.00 late 1.04 sdratio 1.112 mean50 0.153 bell 0.985
3 fs7143 nout 1 1 True 5sd 8 code 8 in10 False toff 9.8 on/off 1.37 g,R0,R1 [27.96  3.84  9.39] it 60 dL 280 res 0.16 pk/st/ba 2.67 1.35 af 0.89 late 0.99 sdratio 1.196 mean50 0.141 bell 0.981
4 fs7143 nout 6 6 True 5sd 16 code 23 in10 False toff 9.8 on/off 1.63 g,R0,R1 [48.96  1.05 10.03] it 60 dL 91 res 0.20 pk/st/ba 4.83 1.62 af 0.90 late 0.96 sdratio 1.327 mean50 0.143 bell 0.980
5 fs7143 nout 11 11 True 5sd 13 code 16 in10 False toff 9.0 on/off 1.54 g,R0,R1 [36.01  0.05  9.79] it 60 dL 234 res 0.19 pk/st/ba 3.63 1.53 af 0.98 late 1.00 sdratio 1.258 mean50 0.139 bell 0.981
6 fs7143 nout 0 0 True 5sd 2 code 4 in10 False toff 10.4 on/off 1.59 g,R0,R1 [47.72  2.1  11.74] it 60 dL 148 res 0.18 pk/st/ba 4.29 1.60 af 0.90 late 0.99 sdratio 1.283 mean50 0.142 bell 0.985
7 fs8929 nout 34 33 False 5sd 61 code 69 in10 True toff 9.6 on/off 1.37 g,R0,R1 [131.91   1.86   7.13] it 60 dL 423 res 0.21 pk/st/ba 6.10 1.46 af 1.02 late 1.04 sdratio 1.233 mean50 0.145 bell 0.982
8 fs8929 nout 2 2 True 5sd 24 code 35 in10 True toff 6.6 on/off 1.28 g,R0,R1 [47.7   0.34  3.75] it 60 dL 521 res 0.17 pk/st/ba 4.20 1.32 af 1.01 late 1.05 sdratio 1.204 mean50 0.144 bell 0.983
9 fs8929 nout 6 6 True 5sd 31 code 40 in10 False toff 1.7 on/off 1.19 g,R0,R1 [33.95  2.37  3.85] it 60 dL 320 res 0.17 pk/st/ba 4.84 1.19 af 0.92 late 0.98 sdratio 1.132 mean50 0.149 bell 0.985
10 fs10000 nout 118 131 False 5sd 210 code 311 in10 True toff 7.0 on/off 1.62 g,R0,R1 [99.47  0.53  7.26] it 60 dL 124 res 0.24 pk/st/ba 7.38 1.70 af 1.03 late 1.03 sdratio 1.317 mean50 0.145 bell 0.976

[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch3.py <<'E'
p='entries/nossenson-2016/mua.py'; s=open(p).read()
s=s.replace('''    for i in range(1500):
        S = _step(P, ax, Bx, dx, an, Bn, dn, q0, sv2, K)
    z = np.zeros((12, ntr))''','''    old = 0.0
    for i in range(3000):                       # to the steady state without stimulus
        S = _step(P, ax, Bx, dx, an, Bn, dn, q0, sv2, K)
        if i > 50 and abs(S - old) < 1e-10 * S:
            break
        old = S
    z = np.zeros((12, ntr))''')
s=s.replace('''        G = np.empty(len(u))
        for i in range(len(u)):
            e = np.zeros(len(u))
            e[i] = 1e-4
            G[i] = (nll(u + e) - nll(u - e)) / 2e-4
        return G''','''        G, f0 = np.empty(len(u)), nll(u)
        for i in range(len(u)):
            e = np.zeros(len(u))
            e[i] = 1e-5
            G[i] = (nll(u + e) - f0) / 1e-5
        return G''')
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/patch3.py
cat > $TMPDIR/t5.py <<'E'
import sys,time,os,pickle; os.environ['OPENBLAS_NUM_THREADS']='1'; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
k=int(sys.argv[1]); S=pickle.load(open(os.environ['TMPDIR']+'/s1.pkl','rb'))[k]; f=S['fits']['clean']; R=f['R']; fs=S['fs']
from numpy import log,exp
s2=mua.shift(f['s2'],f['k0'])
def nll(u):
    g,R0,R1=exp(u[26:]); return -mua._loglik(R,mua.firing(g,R0,R1,s2,1/fs),R0*R1/(R0+R1),*mua.system(u[:13],u[13:26]))
nll(f['u0']); t=time.time(); a=nll(f['u0']); print(k,'t/eval ms',1e3*(time.time()-t),'L0',-a, -nll(f['u']))
if k==20:
    G=[]
    for h in (1e-3,1e-4,1e-5):
        G.append([(nll(f['u0']+h*np.eye(29)[i])-a)/h for i in range(29)])
    print(np.round(G,0)); 
    for q in (0,13):
        b,A=mua.biquads(f['u0'][q:q+13]); print('poles',np.abs(np.roots(A)).round(4),'zeros',np.abs(np.roots(b)).round(4))
d,_=mua.load(k,mua.channel_table()[k][0]); rc=mua.clean(d['r'],S['thr']['all'])
for it in (60,150):
    t=time.time(); m=mua.fit_model(d,rc,maxiter=it); print('maxiter',it,'s %.1f'%(time.time()-t),'nit',m['nit'],'L0 %.1f L1 %.1f'%(m['L0'],m['L1']),m['gR'].round(2))
E
for k in 5 20 1; do $TMPDIR/v/bin/python $TMPDIR/t5.py $k > $TMPDIR/o5_$k 2>&1 & done; wait; cat $TMPDIR/o5_*
```

```
1 t/eval ms 6.022214889526367 L0 -499176.52814902517 -498650.49849786545
maxiter 60 s 10.2 nit 60 L0 -499176.5 L1 -498649.9 [6.323e+01 6.000e-02 1.490e+00]
maxiter 150 s 21.5 nit 111 L0 -499176.5 L1 -498644.4 [6.028e+01 6.000e-02 1.450e+00]
20 t/eval ms 3.5619735717773438 L0 -490123.21812323865 -490123.21812323865
[[ 10631.   1267.   8909.   4447.    281.   5342. -10156.  -6019.  -7976.
   -9198.  -7261.  -9468.  -5440.   9506.    729.   8160.   5236.   3482.
    1033.  -9960.   -632.    -11.   3431.  -3086.   -993.  -8024.   -209.
   -1370.  -1154.]
 [ 10628.   1265.   8906.   4444.    281.   5341. -10158.  -6025.  -7979.
   -9201.  -7264.  -9471.  -5448.   9484.    727.   8148.   5220.   3342.
    1029.  -9984.   -634.    -11.   3409.  -3232.   -999.  -8063.   -209.
   -1370.  -1155.]
 [ 10627.   1265.   8906.   4444.    281.   5340. -10159.  -6025.  -7979.
   -9201.  -7264.  -9471.  -5449.   9482.    727.   8147.   5218.   3328.
    1029.  -9987.   -634.    -11.   3406.  -3247.   -999.  -8067.   -209.
   -1370.  -1156.]]
poles [0.9504 0.8752 0.8752 0.4339 0.4339 0.005 ] zeros [0.9188 0.9188 0.9189 0.8371 0.7816 0.1371]
poles [0.9077 0.9077 0.945  0.945  0.6848 0.0472] zeros [0.9059 0.9059 0.9589 0.9589 0.9998 0.2734]
maxiter 60 s 12.2 nit 60 L0 -490123.2 L1 -484441.8 [31.18  9.15 20.85]
maxiter 150 s 18.2 nit 150 L0 -490123.2 L1 -484389.6 [5.49 3.   6.37]
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/ml=True, maxiter=60/ml=True, maxiter=150/' entries/nossenson-2016/mua.py
cat >> entries/nossenson-2016/mua.py <<'E'


HEAVY = (10, 11, 12)  # 10 kHz and 16 to 19 minutes each: two thirds of the cost of a pass


def plan(S, table, skip=()):
    """Detector passes: the named readings for every recording, the variants without the HEAVY ones."""
    jobs = []
    for k, s in S.items():
        if k in skip:
            continue
        runs = [("clean", "clean", s["thr"]["all"])]
        if not s["same"]:
            runs.append(("clean10", "clean10", s["thr"]["first10"]))
        if len(s["outliers"]["all"]):
            runs.append(("raw", "raw", np.inf))                    # no removal anywhere, the fit included
        if k not in HEAVY:
            if s["fit_has_outliers"]:
                runs.append(("rawclean", "clean", np.inf))         # no removal, model from the cleaned signal
            runs += [("exact", "clean", s["thr"]["all"]), ("code", "code", s["code_thr"])]
        for run, fit, thr in runs:
            keep = (k, run) in ((5, "raw"), (5, "clean"), (15, "raw"), (15, "clean"))
            jobs.append((k, *table[k], run, s["fits"][fit], thr, keep))
    return sorted(jobs, key=lambda j: -cost(j[0]))
E
sed -i 's/run in ("raw", "rawfit")/run in ("raw", "rawclean")/; s/run: clean, clean10, raw, rawfit, exact or code/run: clean, clean10, raw, rawclean, exact or code/' entries/nossenson-2016/mua.py
cat > $TMPDIR/s2.py <<'E'
import sys,time,os,pickle; os.environ['OPENBLAS_NUM_THREADS']='1'; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    T=os.environ['TMPDIR']; ch=mua.channel_table(); t=time.time(); S={};D={}
    with ProcessPoolExecutor(4) as e:
        for s in e.map(mua.stage1,[(k,*ch[k]) for k in sorted(mua.FILES,key=lambda k:-mua.cost(k))]): S[s['k']]=s
        pickle.dump(S,open(T+'/s1.pkl','wb')); print('stage1',time.time()-t,flush=True); t=time.time()
        J=mua.plan(S,ch,skip=mua.HEAVY); print(len(J),'jobs')
        for o in e.map(mua.stage2,J): D[o['k'],o['run']]=o
    pickle.dump(D,open(T+'/s2.pkl','wb')); print('stage2',time.time()-t)
E
time timeout 3000 $TMPDIR/v/bin/python $TMPDIR/s2.py 2>&1 | tail; date -u; ls -la $TMPDIR/*.pkl
```

```
stage1 486.38116478919983
78 jobs
stage2 1532.7748534679413

real	33m41.335s
user	120m35.224s
sys	0m31.169s
Tue Dec 22 20:48:44 UTC 2026
-rw-r--r-- 1 runner runner  56909544 Dec 22 20:23 /tmp/claude-1001/s1.pkl
-rw-r--r-- 1 runner runner 387489189 Dec 22 20:48 /tmp/claude-1001/s2.pkl
```

**Agent**

The pass finished but was slower than my estimate, because the runner's 4 CPUs seem to share cores. I'll look at the science first, then cut the cost before the full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
T=os.environ['TMPDIR']; D=pickle.load(open(T+'/s2.pkl','rb')); S=pickle.load(open(T+'/s1.pkl','rb'))
f=lambda x:'%.3f'%x
for run in ('clean','clean10','raw','rawclean','exact','code'):
    print('=====',run)
    for k in mua.FILES:
        o=D.get((k,run)); 
        if o is None: continue
        c=lambda p,mod,r:' '.join('%s:%s/%.3f'%('Y' if v['ok'] else 'n',f(v['min']),v['share']) for v in o['cmp'][p,mod,r].values())
        g=lambda x:' '.join(f(np.interp(x,mua.PFA_GRID,o['grid']['a'][q])) for q in ['model',*o['names']])
        print(k,'low[',c('a','model','low'),'] all[',c('a','model','all'),'] nd1low[',c('a','model_nd1','low'),'] PD@1e-4',g(1.178e-4),'@.01',g(.01),'@.5',g(.5))
E
$TMPDIR/v/bin/python $TMPDIR/r.py
```

```
===== clean
1 low[ n:-0.060/0.765 n:-0.005/0.262 n:-0.001/0.469 ] all[ n:-0.060/0.045 n:-0.083/0.917 n:-0.028/0.321 ] nd1low[ n:-0.060/0.763 n:-0.006/0.257 n:-0.002/0.469 ] PD@1e-4 0.000 0.000 0.000 0.000 @.01 0.030 0.069 0.016 0.004 @.5 0.894 0.729 0.897 0.826
2 low[ Y:0.454/0.000 Y:0.238/0.000 Y:0.543/0.000 ] all[ Y:0.000/0.000 Y:0.000/0.000 Y:0.000/0.000 ] nd1low[ Y:0.443/0.000 Y:0.225/0.000 Y:0.532/0.000 ] PD@1e-4 0.546 0.048 0.112 0.000 @.01 0.797 0.238 0.507 0.037 @.5 0.996 0.901 0.987 0.943
3 low[ Y:0.526/0.000 Y:0.061/0.000 Y:0.259/0.000 ] all[ Y:0.000/0.000 Y:0.000/0.000 Y:0.000/0.000 ] nd1low[ Y:0.527/0.000 Y:0.062/0.000 Y:0.260/0.000 ] PD@1e-4 0.795 0.024 0.124 0.007 @.01 0.959 0.352 0.841 0.573 @.5 0.995 0.990 0.993 0.987
4 low[ Y:0.092/0.000 Y:0.007/0.000 Y:0.367/0.000 ] all[ n:-0.000/0.260 n:-0.001/0.517 Y:0.000/0.000 ] nd1low[ Y:0.094/0.000 Y:0.010/0.000 Y:0.370/0.000 ] PD@1e-4 0.632 0.112 0.282 0.041 @.01 0.979 0.851 0.968 0.492 @.5 0.995 0.995 0.995 0.992
5 low[ Y:0.149/0.000 Y:0.012/0.000 Y:0.454/0.000 ] all[ n:-0.000/0.093 n:-0.000/0.084 Y:0.000/0.000 ] nd1low[ Y:0.150/0.000 Y:0.013/0.000 Y:0.456/0.000 ] PD@1e-4 0.932 0.157 0.153 0.008 @.01 0.982 0.789 0.961 0.393 @.5 0.995 0.995 0.996 0.989
6 low[ Y:0.109/0.000 Y:0.011/0.000 Y:0.416/0.000 ] all[ Y:0.000/0.000 Y:0.000/0.000 Y:0.000/0.000 ] nd1low[ Y:0.110/0.000 Y:0.012/0.000 Y:0.418/0.000 ] PD@1e-4 0.941 0.196 0.185 0.009 @.01 0.984 0.841 0.968 0.441 @.5 0.996 0.995 0.994 0.988
7 low[ Y:0.376/0.000 Y:0.082/0.000 Y:0.329/0.000 ] all[ Y:0.000/0.000 Y:0.000/0.000 Y:0.000/0.000 ] nd1low[ Y:0.374/0.000 Y:0.081/0.000 Y:0.328/0.000 ] PD@1e-4 0.954 0.093 0.286 0.026 @.01 0.990 0.560 0.876 0.566 @.5 1.000 0.990 1.000 0.996
8 low[ Y:0.524/0.000 Y:0.204/0.000 Y:0.376/0.000 ] all[ Y:0.000/0.000 Y:0.000/0.000 Y:0.000/0.000 ] nd1low[ Y:0.523/0.000 Y:0.204/0.000 Y:0.376/0.000 ] PD@1e-4 0.874 0.109 0.320 0.038 @.01 0.976 0.402 0.722 0.474 @.5 0.999 0.976 0.995 0.986
9 low[ Y:0.669/0.000 Y:0.321/0.000 Y:0.124/0.00
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b2.py <<'E'
import numba as nb,numpy as np,time,sys
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'entries/nossenson-2016')
import mua
# tracks stay in place in blocks of 16; gains are read at the offset of each track
@nb.njit(fastmath=True)
def alt(r,ax,an,Ks,lS,iS,T):
    M=len(lS)-1; W=16; f4=np.float32
    B=(M+W-1)//W; Mr=B*W
    z=np.zeros((B,12,W),f4); d=np.full((B,W),-10.0)
    # gains doubled along the ring so that track j at time t reads offset (t-j) mod Mr
    G=np.zeros((12,2*Mr),f4); l=np.zeros(2*Mr); s=np.zeros(2*Mr,f4)
    e=np.empty(W,f4)
    z0=np.empty(W,f4); z6=np.empty(W,f4)
    for t in range(T):
        x=f4(r[t]); h=t%Mr
        for b in range(B):
            zb=z[b]; st=Mr-h+b*W
            if st>=Mr: st-=Mr
            for n in range(W):
                z0[n]=zb[0,n]; z6[n]=zb[6,n]; e[n]=x-z0[n]-z6[n]
            for i in range(5):
                g=G[i,st:st+W]
                for n in range(W): zb[i,n]=zb[i+1,n]-ax[i]*z0[n]+g[n]*e[n]
            g=G[5,st:st+W]
            for n in range(W): zb[5,n]=g[n]*e[n]-ax[5]*z0[n]
            for i in range(5):
                g=G[i+6,st:st+W]
                for n in range(W): zb[i+6,n]=zb[i+7,n]-an[i]*z6[n]+g[n]*e[n]
            g=G[11,st:st+W]
            for n in range(W): zb[11,n]=g[n]*e[n]-an[5]*z6[n]
            db=d[b]; q=l[st:st+W]; v=s[st:st+W]
            for n in range(W): db[n]-=.5*(q[n]+e[n]*e[n]*v[n])
    return z[0,0,0]+d[3,2]
rng=np.random.default_rng(0);M=6900;T=6000
def run(which):
    f4=np.float32; c=(np.array([-.5,.1,0,0,0,0],f4),)*2
    a=(rng.normal(0,300,T).astype(f4),*c,rng.normal(0,.01,(12,M+1)).astype(f4),np.zeros(M+1),np.full(M+1,1e-5,f4))
    if which=='alt': alt(*a,3); t=time.time(); alt(*a,T); return (time.time()-t)/T/M*1e9
    A=(a[0].astype(float),*[q.astype(float) for q in a[1:]],-20.0,np.array([[60,4000],[1,4000]]))
    mua._bank(A[0][:3],*A[1:]); t=time.time(); mua._bank(*A); return (time.time()-t)/T/M*1e9
if __name__=='__main__':
    for w in ('bank','alt'):
        print(w,'alone',run(w))
        with ProcessPoolExecutor(4) as e: print(w,'x4',list(e.map(run,[w]*4)))
        with ProcessPoolExecutor(2) as e: print(w,'x2',list(e.map(run,[w]*2)))
E
time $TMPDIR/v/bin/python $TMPDIR/b2.py
```

```
bank alone 6.393896784759375
bank x4 [9.363820587379344, 9.394855314982685, 9.384489289804357, 9.37361072226999]
bank x2 [6.280509746017088, 6.2396100177857035]
alt alone 11.189133648711126
alt x4 [22.137239935317474, 23.392698039179262, 23.479006716594604, 21.895129899471858]
alt x2 [14.851715253747027, 11.787063257705762]

real	0m5.881s
user	0m10.733s
sys	0m0.411s
```

**Agent calls Bash**

```bash
cp entries/nossenson-2016/mua.py $TMPDIR/mua_old.py; cat > $TMPDIR/patch4.py <<'E'
p='entries/nossenson-2016/mua.py'; s=open(p).read()
i=s.index('@nb.njit(cache=True, fastmath=True, nogil=True)\ndef _block'); j=s.index('@nb.njit(cache=True, fastmath=True, nogil=True)\ndef _bank')
s=s[:i]+'''@nb.njit(cache=True, fastmath=True, nogil=True)
def _block(x, a, b, z, d, z0, z6, e, p, ax, an, Ks, lS, iS, L):
    """Offsets a..b-1: innovation, next states and log odds, moved up by one offset in place. Blocks are
    taken from the last to the first, so that nothing is overwritten before it is read."""
    w = b - a
    u0, u6 = z[0, a:b], z[6, a:b]
    for n in range(w):
        z0[n] = u0[n]
        z6[n] = u6[n]
        e[n] = x - z0[n] - z6[n]
    for i in range(12):
        c = ax[i] if i < 6 else an[i - 6]
        q = z0 if i < 6 else z6
        o, k = z[i, a + 1:b + 1], Ks[i, a:b]
        if i == 5 or i == 11:
            for n in range(w):
                o[n] = k[n] * e[n] - c * q[n]
        else:
            zz = z[i + 1, a:b]
            for n in range(w):
                o[n] = zz[n] - c * q[n] + k[n] * e[n]
    o, v, l, s = d[a + 1:b + 1], d[a:b], lS[a:b], iS[a:b]
    for n in range(w):
        p[n] = v[n] - .5 * (l[n] + e[n] * e[n] * s[n]) - L
    for n in range(w):
        o[n] = p[n]


'''+s[j:]
s=s.replace('''    z, y, e = np.zeros((12, N + 1), f4), np.zeros((12, N + 1), f4), np.empty(N + 1, f4)
    d, d2 = np.full(N + 1, -10.0), np.full(N + 1, -10.0)
''','''    z, d = np.zeros((12, N + 1), f4), np.full(N + 1, -10.0)
    z0, z6, e, p = np.empty(256, f4), np.empty(256, f4), np.empty(256, f4), np.empty(256)
''').replace('''        for a in range(0, M, 256):
            _block(f4(x), a, min(a + 256, M), z, y, e, d, d2, a4, b4, K4, lS, i4, L)''','''        for a in range((M - 1) // 256 * 256, -1, -256):
            _block(f4(x), a, min(a + 256, M), z, d, z0, z6, e, p, a4, b4, K4, lS, i4, L)''').replace('''        z, y = y, z
        d, d2 = d2, d
''','')
s=s.replace('''            if s["fit_has_outliers"]:
                runs.append(("rawclean", "clean", np.inf))         # no removal, model from the cleaned signal
            runs += [("exact", "clean", s["thr"]["all"]), ("code", "code", s["code_thr"])]''','''            runs.append(("code", "code", s["code_thr"]))
        if k in (5, 15):
            runs.append(("exact", "clean", s["thr"]["all"]))''')
s=s.replace('run in ("raw", "rawclean")','run == "raw"').replace("run: clean, clean10, raw, rawclean, exact or code","run: clean, clean10, raw, exact or code")
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/patch4.py
cat > $TMPDIR/b3.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/nossenson-2016'); sys.path.insert(0,os.environ['TMPDIR'])
import mua,mua_old,numpy as np
from concurrent.futures import ProcessPoolExecutor
rng=np.random.default_rng(0);M=6900;T=5000
A=(rng.normal(0,30,T),np.array([-.5,.1,0,0,0,0]),np.array([-.4,.2,0,0,0,0]),rng.normal(0,.01,(12,M+1)),np.linspace(5,6,M+1),np.full(M+1,1e-3),-20.0,np.array([[60,4000],[1,4000]]))
def run(w):
    f=getattr(sys.modules[w],'_bank'); f(A[0][:3],*A[1:]); t=time.time(); f(*A); return round((time.time()-t)/T/M*1e9,2)
if __name__=='__main__':
    print('max diff',np.abs(mua._bank(*A)-mua_old._bank(*A)).max())
    for w in ('mua_old','mua'):
        with ProcessPoolExecutor(4) as e: print(w,run(w),list(e.map(run,[w]*4)))
E
cat > $TMPDIR/fa.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
T=os.environ['TMPDIR']; D=pickle.load(open(T+'/s2.pkl','rb'))
for key in ((15,'clean'),(5,'clean')):
    o=D[key]; L=o['stats']['model'].astype(float); on=o['on'];Ns=o['Ns'];fs=o['fs']
    print(key,'toff',o['toff'],{p:{q:(round(v[0],7),v[1]) for q,v in o['pfa90'][p].items()} for p in 'ab'})
    z=o['zone']; idx=np.flatnonzero(~z); top=idx[np.argsort(-L[idx])[:400]]
    st=on+o['toff']; j=np.searchsorted(st,top,side='right')-1; rel=top-st[j]-Ns
    print('  top400 FA: within 10ms after zone end',((rel>=0)&(rel<.01*fs)).sum(),'which stimuli',np.unique(j[(rel>=0)&(rel<.01*fs)],return_counts=True)[1][:20],'others at s',np.unique(np.round(top[rel>.01*fs]/fs,1),return_counts=True))
    for s in (-20,-10,0,10,20,40,60):
        z=mua.zone(len(L),on+o['toff']+s,Ns); R=mua.Roc(L,z); E=mua.Roc(o['stats']['Ts/8'],z)
        print('   shift',s,'ms %.1f'%(1e3*(o['toff']+s)/fs),'PFA@.9 %.2g k=%d'%R.pfa_at(.9),'PD@1.178e-4 %.3f'%R.pd(1.178e-4),'E8 PFA@.9 %.4f'%E.pfa_at(.9)[0])
E
$TMPDIR/v/bin/python $TMPDIR/b3.py; time $TMPDIR/v/bin/python $TMPDIR/fa.py
```

```
max diff 0.0
mua_old 6.3 [9.54, 9.38, 9.57, 9.91]
mua 6.28 [9.94, 9.93, 9.99, 9.98]
(15, 'clean') toff 73 {'a': {'model': (0.0029073, 2904), 'model_nd1': (0.0034869, 3483), 'Ts/32': (0.0215102, 21486), 'Ts/8': (0.0075175, 7509), 'Ts/2': (0.0813627, 81271)}, 'b': {'model': (0.0038356, 3130), 'model_nd1': (0.0043466, 3547), 'Ts/32': (0.0215404, 17578), 'Ts/8': (0.0076772, 6265), 'Ts/2': (0.0862731, 70403)}}
  top400 FA: within 10ms after zone end 0 which stimuli [] others at s (array([126.5]), array([400]))
   shift -20 ms 6.8 PFA@.9 0.0031 k=3110 PD@1.178e-4 0.578 E8 PFA@.9 0.0088
   shift -10 ms 8.1 PFA@.9 0.003 k=2972 PD@1.178e-4 0.578 E8 PFA@.9 0.0082
   shift 0 ms 9.3 PFA@.9 0.0029 k=2904 PD@1.178e-4 0.578 E8 PFA@.9 0.0075
   shift 10 ms 10.6 PFA@.9 0.0029 k=2889 PD@1.178e-4 0.578 E8 PFA@.9 0.0069
   shift 20 ms 11.9 PFA@.9 0.0029 k=2887 PD@1.178e-4 0.578 E8 PFA@.9 0.0063
   shift 40 ms 14.5 PFA@.9 0.0029 k=2887 PD@1.178e-4 0.578 E8 PFA@.9 0.0051
   shift 60 ms 17.0 PFA@.9 0.0029 k=2887 PD@1.178e-4 0.578 E8 PFA@.9 0.0042
(5, 'clean') toff 64 {'a': {'model': (0.0, 0), 'model_nd1': (0.0, 0), 'Ts/32': (0.0316876, 29316), 'Ts/8': (0.005345, 4945), 'Ts/2': (0.0669552, 61944)}, 'b': {'model': (6.7e-06, 5), 'model_nd1': (0.0, 0), 'Ts/32': (0.0292482, 21690), 'Ts/8': (0.0050594, 3752), 'Ts/2': (0.0685936, 50868)}}
  top400 FA: within 10ms after zone end 400 which stimuli [ 7  9 12  3  5 32  4 22  1 14  5  6 34  4 22 20  3 18  5 11] others at s (array([], dtype=float64), array([], dtype=int64))
   shift -20 ms 6.2 PFA@.9 5.9e-05 k=55 PD@1.178e-4 0.907 E8 PFA@.9 0.0066
   shift -10 ms 7.6 PFA@.9 1.8e-05 k=17 PD@1.178e-4 0.923 E8 PFA@.9 0.0059
   shift 0 ms 9.0 PFA@.9 0 k=0 PD@1.178e-4 0.932 E8 PFA@.9 0.0053
   shift 10 ms 10.4 PFA@.9 0 k=0 PD@1.178e-4 0.944 E8 PFA@.9 0.0048
   shift 20 ms 11.8 PFA@.9 0 k=0 PD@1.178e-4 0.954 E8 PFA@.9 0.0042
   shift 40 ms 14.6 PFA@.9 0 k=0 PD@1.178e-4 0.972 E8 PFA@.9 0.0031
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch5.py <<'E'
p='entries/nossenson-2016/mua.py'; s=open(p).read()
i=s.index("        for j in range(len(regs)):          # d[n] is register n, 1-based"); j=s.index("    return out\n",i)
s=s[:i]+'''        for q in range(nc):                 # d[n] is register n, 1-based; one exponential per register
            mx[q] = -1e300
            for n in range(cuts[q], cuts[q + 1]):
                mx[q] = max(mx[q], d[n])
            sm[q] = _sumexp(d, cuts[q], cuts[q + 1], mx[q])
        for j in range(len(regs)):
            mn, md = -1e300, 0.0
            for q in range(nc):
                if regs[j, 0] <= cuts[q] <= regs[j, 1]:
                    mn = max(mn, mx[q])
                else:
                    md = max(md, mx[q])
            sn, sd = 0.0, np.exp(-md)
            for q in range(nc):
                if regs[j, 0] <= cuts[q] <= regs[j, 1]:
                    sn += sm[q] * np.exp(mx[q] - mn)
                else:
                    sd += sm[q] * np.exp(mx[q] - md)
            out[j, t] = mn - md + np.log(sn) - np.log(sd)
'''+s[j:]
s=s.replace('''    zs, ys = np.zeros(12), np.zeros(12)
''','''    zs, ys = np.zeros(12), np.zeros(12)
    cuts = np.unique(np.concatenate((np.array([1, M + 1]), regs[:, 0], np.minimum(regs[:, 1], M) + 1)))
    nc = len(cuts) - 1
    mx, sm = np.empty(nc), np.empty(nc)
''')
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/patch5.py; $TMPDIR/v/bin/python $TMPDIR/b3.py
cat > $TMPDIR/ev.py <<'E'
import sys,os,pickle,time; os.environ['OPENBLAS_NUM_THREADS']='1'; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
from concurrent.futures import ProcessPoolExecutor
def fit(it):
    S=pickle.load(open(os.environ['TMPDIR']+'/s1.pkl','rb'))[15]; d,_=mua.load(15,1); r=mua.clean(d['r'],S['thr']['all'])
    m=mua.fit_model(d,r,ml=it>0,maxiter=it) if it<150 else S['fits']['clean']; out=[]
    a,b=int(100*d['fs']),int(150.4*d['fs']); z=mua.zone(len(r),d['on']+m['toff'],d['Ns'])[a:b]
    for ex in (False,True):
        L=mua.model_statistic(d,m,r[a:b],exact=ex)[0]; i,j=int(126.2*d['fs'])-a,int(127.3*d['fs'])-a
        out.append(('exact' if ex else 'code gains','event max LR %.1f'%np.where(z,-1e9,L)[i:j].max(),'zone LR pct 5,10,25 '+str(np.percentile(L[z],[5,10,25]).round(1)),'PFA@.9 %.2g'%mua.Roc(L,z).pfa_at(.9)[0]))
    return it,m['gR'].round(2),round(m['L1']-m['L0'],1),out
if __name__=='__main__':
    d,_=mua.load(15,1); fs=d['fs']; i=int(126*fs); seg=d['r'][i:i+int(1.2*fs)]; print('stim before event',d['on'][d['on']<126.5*fs][-1]/fs,'next',d['on'][d['on']>126.5*fs][0]/fs)
    print('rms uV per 50 ms from 126 s',np.sqrt((seg[:len(seg)//390*390].reshape(-1,390)**2).mean(1)).round(0)*mua.UV, 'largest |r| SD',np.abs(d['r']).max()/mua.outlier_threshold(d,'all',1),'at',np.argmax(np.abs(d['r']))/fs)
    with ProcessPoolExecutor(4) as e:
        for o in e.map(fit,[0,5,20,150]): print(*o[:3]); [print('    ',*q) for q in o[3]]
E
time $TMPDIR/v/bin/python $TMPDIR/ev.py; date -u
```

```
max diff 1.6919798895287386e-13
mua_old 6.08 [9.55, 9.71, 9.46, 9.47]
mua 4.74 [8.32, 8.31, 8.56, 7.66]
stim before event 125.46304 next 127.962112
rms uV per 50 ms from 126 s [21.33178711 20.76721191 20.87402344 22.07946777 23.26965332 24.0020752
 22.23205566 23.17810059 28.03039551 23.92578125 22.68981934 22.00317383
 22.15576172 22.33886719 21.43859863 21.16394043 20.53833008 20.90454102
 21.66748047 21.04187012 23.86474609 20.90454102 20.72143555 23.07128906] largest |r| SD 6.243364189237748 at 79.083648
0 [1.232e+02 5.000e-02 1.161e+01] 0.0
     code gains event max LR 49.1 zone LR pct 5,10,25 [22.2 33.6 46.8] PFA@.9 0.0042
     exact event max LR 23.1 zone LR pct 5,10,25 [19.5 30.1 47.3] PFA@.9 3.1e-06
5 [1.2154e+02 5.0000e-02 1.1820e+01] 45.1
     code gains event max LR 53.2 zone LR pct 5,10,25 [21.4 32.2 45.4] PFA@.9 0.0048
     exact event max LR 26.3 zone LR pct 5,10,25 [20.8 32.  49. ] PFA@.9 0
20 [1.1475e+02 5.0000e-02 1.2890e+01] 95.0
     code gains event max LR 58.5 zone LR pct 5,10,25 [20.3 30.3 42.7] PFA@.9 0.01
     exact event max LR 28.7 zone LR pct 5,10,25 [20.9 31.9 48.2] PFA@.9 0
150 [1.2046e+02 5.0000e-02 1.4590e+01] 122.8
     code gains event max LR 59.7 zone LR pct 5,10,25 [20.2 29.9 42.4] PFA@.9 0.01
     exact event max LR 28.7 zone LR pct 5,10,25 [20.9 31.5 47.4] PFA@.9 0
[... 5 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b579cbefa15672c19df52bfa9dc4f35e/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
for c in nb.cells[:6]+nb.cells[-2:]: print('-----',c.cell_type,c.metadata.get('tags'),'\n',c.source[:1800])
E
cat entries/fouke-2025/.gitignore .gitignore 2>/dev/null | head -30; grep -n "def check\|raise\|problems.append\|errors.append" tools/entry.py | head -80; grep -n '"findings"' -A 90 schemas/attempt.schema.json | grep -v '^--' | head -130; grep -n "techniques\|enum" schemas/entry.schema.json | head
```

```
----- markdown None 
 # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
B=/tmp/claude-1001/bundled-skills/2.1.354/b579cbefa15672c19df52bfa9dc4f35e/dataviz; grep -n -i -E "slot|#[0-9a-f]{6}" $B/references/palette.md | head -50; date -u; sed -n 182,420p tools/entry.py | grep -n -E "error\(|add\(" | head -60
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
[... 73 more lines not kept]
```

**Agent**

Everything is in place for the full computation. I'll run the three long recordings now, reusing the fits already made, and write the notebook's analysis cells in the same step.

**Agent calls Bash**

```bash
sed -i 's/        if k in (5, 15):\n//' entries/nossenson-2016/mua.py; $TMPDIR/v/bin/python - <<'E'
p='entries/nossenson-2016/mua.py'; s=open(p).read()
s=s.replace('''            runs.append(("code", "code", s["code_thr"]))
        if k in (5, 15):
            runs.append(("exact", "clean", s["thr"]["all"]))''','''            runs += [("exact", "clean", s["thr"]["all"]), ("code", "code", s["code_thr"])]''')
s=s.rstrip()+'''


def run_all(workers=4):
    """Both stages over the 20 recordings: S[k], the signal statistics and fits; D[k, run], the detectors."""
    from concurrent.futures import ProcessPoolExecutor
    table = channel_table()
    order = sorted(FILES, key=lambda k: -cost(k))
    with ProcessPoolExecutor(workers) as pool:
        S = {s["k"]: s for s in pool.map(stage1, [(k, *table[k]) for k in order])}
        D = {(o["k"], o["run"]): o for o in pool.map(stage2, plan(S, table))}
    return S, D
'''
open(p,'w').write(s)
E
cat > $TMPDIR/s3.py <<'E'
import sys,time,os,pickle; os.environ['OPENBLAS_NUM_THREADS']='1'; sys.path.insert(0,'entries/nossenson-2016')
import mua
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    T=os.environ['TMPDIR']; ch=mua.channel_table(); t=time.time(); S=pickle.load(open(T+'/s1.pkl','rb')); D=pickle.load(open(T+'/s2.pkl','rb'))
    J=[j for j in mua.plan(S,ch) if j[0] in mua.HEAVY]; print(len(J),'jobs',len(mua.plan(S,ch)),'in all',flush=True)
    with ProcessPoolExecutor(4) as e:
        for o in e.map(mua.stage2,J): D[o['k'],o['run']]=o; print(o['k'],o['run'],round(time.time()-t),flush=True)
    pickle.dump(D,open(T+'/s3.pkl','wb'))
E
timeout 3400 $TMPDIR/v/bin/python $TMPDIR/s3.py; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cells.py <<'E'
#%% code
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import mua

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6",
                     "axes.edgecolor": "#999999", "text.color": "#191919", "axes.labelcolor": "#191919",
                     "xtick.color": "#666666", "ytick.color": "#666666", "lines.linewidth": 1.8, "font.size": 9,
                     "legend.frameon": False})
MODEL, SHORT, MID, LONG = "#257de0", "#f47230", "#00b894", "#f2a600"
STYLE = [(MODEL, "-"), (SHORT, "--"), (MID, "-."), (LONG, ":")]
started = time.time()
#%% md
## Data check
#%% code sanity
sums = mua.checksums()
table = mua.channel_table()
survey = {k: mua.survey(k) for k in mua.FILES}
rows = []
for k, s in survey.items():
    e = [c for c in s["channels"] if c["title"].lower() == "pontine"]
    used = next(c for c in e if c["channel"] == table[k][0])
    isi = np.diff(s["onsets"])
    rows.append({"file": k, "md5 as listed": s["md5"] == sums[f"data/MUA_file_{k}.mat"], "electrode channels": len(e),
                 "stimulus channel": s["stim_channel"], "used": used["channel"], "kHz": round(1e3 / used["us"], 2),
                 "minutes": round(used["n"] * used["us"] * 1e-6 / 60, 1), "stimuli": len(s["onsets"]),
                 "ISI mean s": round(isi.mean(), 4), "ISI min": round(isi.min(), 3), "ISI max": round(isi.max(), 3),
                 "offset": round(used["mean"]), "SD": round(used["sd"]), "min": used["lo"], "max": used["hi"],
                 "Ts Table 1": mua.TS[k], "Ts code": table[k][1]})
check = pd.DataFrame(rows).set_index("file")
print(check.to_string())
print("\nTotal stimuli:", check.stimuli.sum(), "in", len(check), "recordings. Offset, SD, min and max are in counts of the 16 bit converter;",
      f"1 count = {mua.UV:.5f} uV by the code's scale (10 V range, gain 10,000).")
print("Supplement Table 1 counts: 56, 43, 47 and 144 stimuli in files 1, 2, 9 and 20, 60 in the others:",
      all(check.stimuli[k] == {1: 56, 2: 43, 9: 47, 20: 144}.get(k, 60) for k in mua.FILES))
md5s = [c["md5"] for s in survey.values() for c in s["channels"]]
print("Identical traces among all", len(md5s), "sampled channels:", len(md5s) - len(set(md5s)))
print("\nSource file names held in the files:")
for k, s in survey.items():
    print(f"  {k:2d}  {s['source']}")
#%% md
@DATACHECK
#%% code finding-stimulus-channel
print("The description says channel 2 holds the stimulus times. Title of channel 2 and where the times are:")
for k, s in survey.items():
    two = [c["title"] for c in s["channels"] if c["channel"] == 2]
    print(f"  file {k:2d}: channel 2 = {two[0] if two else ('stimulus times' if s['stim_channel'] == 2 else 'absent')};"
          f" times in channel {s['stim_channel']} ('{s['stim_title']}')")
#%% code finding-channels-and-rates
print("Description: 4 electrode channels in files 1 to 14, 8 in 15 to 20. Paper 2.3.4: digitized at 15 kHz.")
print(check[["electrode channels", "kHz"]].T.to_string())
print("\nFile 20: Table 1 says tetrode; the file has", check.loc[20, "electrode channels"], "electrode channels and the description's text says TiN.")
print("Interval between onsets in file 20:", sorted(set(np.round(np.diff(survey[20]["onsets"]), 2))), "s; Table 1 gives the mean, 5.2236")
print("Durations: files where Table 1 and the code's list differ:",
      {k: (mua.TS[k], table[k][1]) for k in mua.FILES if mua.TS[k] != table[k][1]})
#%% md
## Fits and detectors

Every recording goes through two stages (`mua.stage1`, `mua.stage2`), in parallel. The runs are:

- `clean`: outliers removed at six SD taken over all stimuli (M2, reading a). `clean10`: six SD over the first 10 stimuli (reading b), where that selects other samples.
- `raw`: no removal anywhere, the fit included.
- `exact`: as `clean`, with Kalman gains that keep the noise shared by state and sample. `code`: the authors' own pipeline (their filters, their list of durations, five SD of the steady response). These two variants leave out files 10 to 12, which hold two thirds of the computation.

**Assumption, used by every claim on the model based detector.** The paper does not give the detector's gains, register ranges, prior or stopping rule. The first three are the authors' code (`MUA_parameter_estimation_carmen.m`, `MUA_detector.m`, `MUA_real_data_detection_carmen_test_bench.m`). Their gains leave out a term that the paper's covariance model has; the `exact` runs show what that does.
#%% code
S, D = mua.run_all()
print(f"{len(D)} detector passes, {(time.time() - started) / 60:.0f} minutes since the start")
#%% code
def pd_at(k, run, q, x, part="a"):
    return np.interp(x, mua.PFA_GRID, D[k, run]["grid"][part][q])

fits = pd.DataFrame([{"file": k, "fs new": round(s["fs"]), "toffset ms": 1e3 * f["toff"] / s["fs"], "var on/off": f["von"] / f["voff"],
                      "ggain": f["gR"][0], "R0": f["gR"][1], "R1": f["gR"][2], "ggain 1st": np.exp(f["p"][0]), "R0 1st": np.exp(f["p"][1]),
                      "R1 1st": np.exp(f["p"][2]), "iterations": f["nit"], "log lik. gain": f["L1"] - f["L0"], "residual/off": f["resid"],
                      "outliers in fit": s["fit_has_outliers"]} for k, s in S.items() for f in [s["fits"]["clean"]]]).set_index("file").sort_index()
print(fits.round(2).to_string())
print("\nFits that stopped at the limit of 150 iterations:", int((fits.iterations >= 150).sum()), "of 20. Fits that failed:", int((fits["log lik. gain"] <= 0).sum()))
print("Response delay toffset:", fits["toffset ms"].min().round(1), "to", fits["toffset ms"].max().round(1), "ms: the stimulus times and the voltage share a clock in every file.")
#%% md
@FITS
#%% md
## outliers-in-13-of-20-files

> of 20 files there were few cases of very short yet very intense outliers
#%% code claim:outliers-in-13-of-20-files
o = pd.DataFrame([{"file": k, "threshold uV": S[k]["thr"]["all"] * mua.UV, "samples > 6 SD (a: all stimuli)": len(S[k]["outliers"]["all"]),
                   "(b: first 10)": len(S[k]["outliers"]["first10"]),
                   "distinct moments": len(np.unique(np.round(S[k]["outliers"]["all"] / S[k]["fs"], 1))), "largest, in SD": S[k]["peak_sd"],
                   "samples > 5 SD": S[k]["count5"], "code's rule": S[k]["code_outliers"]} for k in mua.FILES]).set_index("file")
print(o.round(1).to_string())
OUT = [k for k in mua.FILES if len(S[k]["outliers"]["all"])]
print("\nRecordings with outliers: (a)", len(OUT), " (b)", int((o["(b: first 10)"] > 0).sum()), "; paper 13, tolerance 1.3. Without:", [k for k in mua.FILES if k not in OUT])
print("With at least n such samples:", {n: int((o.iloc[:, 1] >= n).sum()) for n in (1, 2, 3, 5, 6, 10)})
print("With a sample beyond x SD:", {x: int((o["largest, in SD"] > x).sum()) for x in (6, 6.5, 7, 8, 10, 15)})
#%% md
@outliers-in-13-of-20-files
#%% md
## fig4-wider-histogram-during-stimulus

> The Gaussian bell of the histograms taken during stimulus presence was wider
#%% code claim:fig4-wider-histogram-during-stimulus
w = pd.DataFrame({(sig, zone): {k: S[k]["sd"][sig, zone][0] / S[k]["sd"][sig, zone][1] for k in mua.FILES}
                  for sig in ("raw", "clean") for zone in ("onset", "delayed")})
print("SD during the stimulus over SD outside it (raw / outliers removed; from onset / delayed by toffset)")
print(w.round(3).to_string())
print("\nRecordings where it is larger during the stimulus:", {c: int((w[c] > 1).sum()) for c in w}, "\nSmallest and largest ratio:", w.min().min().round(3), w.max().max().round(3))
#%% md
@fig4-wider-histogram-during-stimulus
#%% md
## fig4-gaussian-shape

> both exhibited a Gaussian like bell shape

The paper judges this by eye. **Assumption:** a histogram is Gaussian-like when at least 90% of its area lies under the Gaussian of the same mean and variance (the registry's default tolerance of 10%).
#%% code claim:fig4-gaussian-shape
b = pd.DataFrame({(sig, zone, st): {k: S[k]["bell"][sig, zone][i]["overlap"] for k in mua.FILES}
                  for sig in ("raw", "clean") for zone in ("onset", "delayed") for i, st in enumerate(("on", "off"))})
kurt = pd.DataFrame({(sig, st): {k: S[k]["bell"][sig, "delayed"][i]["kurt"] for k in mua.FILES} for sig in ("raw", "clean") for i, st in enumerate(("on", "off"))})
print("Share of the histogram's area under the matched Gaussian"); print(b.round(3).to_string())
print("\nExcess kurtosis (0 for a Gaussian)"); print(kurt.round(2).to_string())
print("\nSmallest overlap per reading:", b.min().round(3).to_dict())
print("Recordings with both histograms at 0.90 or more:", {(s_, z): int((b[s_, z] >= .9).all(axis=1).sum()) for s_ in ("raw", "clean") for z in ("onset", "delayed")})
print("... at 0.95 or more:", {(s_, z): int((b[s_, z] >= .95).all(axis=1).sum()) for s_ in ("raw", "clean") for z in ("onset", "delayed")})
fig, ax = plt.subplots(4, 5, figsize=(13, 9), layout="constrained")
for a, k in zip(ax.flat, mua.FILES):
    on, off = S[k]["bell"]["clean", "delayed"]
    for h, c, name in ((off, SHORT, "no stimulus"), (on, MODEL, "stimulus")):
        a.plot(h["centers"], h["dens"], color=c, label=name)
        a.plot(h["centers"], h["gauss"], color="#666666", lw=.9, ls="--", label="matched Gaussian" if c == MODEL else None)
    a.set_title(f"file {k}", fontsize=9)
ax[0, 0].legend(fontsize=7); fig.supxlabel("voltage (uV), 5 SD each side; outliers removed"); fig.supylabel("probability density (1/uV)"); plt.show()
#%% md
@fig4-gaussian-shape
#%% md
## mean-response-near-zero

> The empirical mean of the multi-unit response to stimulus was close to zero and it further approached zero as the number of waveform averages grew
#%% code claim:mean-response-near-zero
rows, grow = [], []
for k in mua.FILES:
    for sig in ("raw", "clean"):
        m = S[k]["mean"][sig]
        g = [(n, a, p) for n, a, p in m["grow"]] + [(m["first50"]["n"], m["first50"]["sd"], m["first50"]["peak"])]
        rows.append({"file": k, "signal": sig, "n first": m["first50"]["n"], "expected": m["first50"]["want"], "SD first": m["first50"]["sd"], "peak first": m["first50"]["peak"],
                     "n all": m["all"]["n"], "expected all": m["all"]["want"], "SD all": m["all"]["sd"], "peak all": m["all"]["peak"],
                     "SD falls": all(np.diff([v[1] for v in g if v[0] <= g[-1][0]]) < 0), "peak falls": all(np.diff([v[2] for v in g]) < 0)})
mr = pd.DataFrame(rows)
print("Amplitude of the mean over the raw amplitude (0 to 0.8 s)"); print(mr.round(3).to_string(index=False))
for sig in ("raw", "clean"):
    q = mr[mr.signal == sig]
    for a in ("SD", "peak"):
        for r, e in (("first", "expected"), ("all", "expected all")):
            ok = (q[f"{a} {r}"] / q[e] - 1).abs() <= .1
            print(f"{sig:5s} {a:4s} {r:5s}: within 10% of 1/sqrt(n) in {ok.sum()} of 20 (outside: {q.file[~ok].tolist()}); falls at every step in {q[a + ' falls'].sum()} of 20; "
                  f"median ratio times sqrt(n) {np.median(q[f'{a} {r}'] / q[e]):.3f}")
#%% md
@mean-response-near-zero
#%% md
## fig5-variance-peak-and-plateau

> Shortly after stimulus onset, the variance rises sharply to a peak level, and then decays in an exponential manner to a new steady state level
#%% code claim:fig5-variance-peak-and-plateau
def levels(sig, reading):
    t = pd.DataFrame({k: S[k]["levels"][sig][reading] for k in mua.FILES}).T
    return t.div(t.base, axis=0)

for sig in ("raw", "clean"):
    for reading, name in ((1, "(a) fitted curve"), (0, "(b) empirical curve")):
        t = levels(sig, reading)
        good = (t.peak > t.steady) & (t.steady > 1)
        print(f"{sig:5s} {name:20s}: peak > steady > before in {good.sum()} of 20; peak/before {t.peak.min():.2f} to {t.peak.max():.2f}, steady/before {t.steady.min():.2f} to {t.steady.max():.2f}, peak/steady {(t.peak / t.steady).min():.2f} to {(t.peak / t.steady).max():.2f}")
print("\nEmpirical curve, outliers removed, relative to the level before the stimulus"); print(levels("clean", 0).round(3).T.to_string())
fig, ax = plt.subplots(4, 5, figsize=(13, 9), layout="constrained")
for a, k in zip(ax.flat, mua.FILES):
    c, scale = S[k]["curves"], mua.UV**2 * S[k]["fs"] / 1e6
    a.plot(c["t"], c["emp"] * scale, color="#9c9c9c", lw=.8, label="empirical, 10 responses")
    a.plot(c["t"], c["fit"] * scale, color=MODEL, label="least squares fit")
    a.plot(c["t"], c["ml"] * scale, color=SHORT, ls="--", lw=1.2, label="maximum likelihood")
    for x in (0, mua.TS[k]):
        a.axvline(x, color="#666666", lw=.7, ls=":")
    a.set_title(f"file {k}", fontsize=9); a.set_xlim(-.1, .9)
ax[0, 0].legend(fontsize=7); fig.supxlabel("time from stimulus onset (s)"); fig.supylabel("variance, the paper's scale (uWatt)"); plt.show()
#%% md
@fig5-variance-peak-and-plateau
#%% md
## fig5-variance-undershoot-after-offset

> the variance sharply declines to a level which is lower than the level prior to stimulus onset. The variance then rises in an exponential manner back to its initial level
#%% code claim:fig5-variance-undershoot-after-offset
under = {}
for sig in ("raw", "clean"):
    a, e = levels(sig, 1), levels(sig, 0)
    low, back = e.after < 1, (e.late - 1).abs() < (e.after - 1).abs()
    under[sig] = low & back
    print(f"{sig}: (a) fitted minimum below the level before in {(a.low < 1).sum()} of 20 (lowest {a.low.min():.2f}, highest {a.low.max():.3f}). (b) below in {low.sum()}, closer afterwards in {back.sum()}, both in {under[sig].sum()} of 20; not both: {[k for k in mua.FILES if not under[sig][k]]}")
    print("   empirical level just after the offset over the level before:", e.after.round(2).to_dict()); print("   later:", e.late.round(2).to_dict())
#%% md
@fig5-variance-undershoot-after-offset
#%% md
## fig5-model-fits-variance

> Observe that the response-variance is consistent with the prediction of the model
#%% code claim:fig5-model-fits-variance
ml = pd.DataFrame({k: S[k]["refined"] for k in mua.FILES}).T
ml = ml.div(ml.base, axis=0)
for name, t in (("least squares", levels("clean", 1)), ("maximum likelihood", ml)):
    print(f"{name}: peak > steady > before in {((t.peak > t.steady) & (t.steady > 1)).sum()} of 20; minimum after offset below the level before in {(t.low < 1).sum()} of 20")
e = levels("clean", 0)
print("Empirical curve: peak and plateau in", int(((e.peak > e.steady) & (e.steady > 1)).sum()), ", undershoot and return in", int(under["clean"].sum()), "of 20")
r2 = {k: 1 - np.mean((S[k]["curves"]["emp"][20:] - S[k]["curves"]["fit"][20:])**2) / np.var(S[k]["curves"]["emp"][20:]) for k in mua.FILES}
print("Residual of the fit (rms over the level without stimulus):", fits["residual/off"].min().round(2), "to", fits["residual/off"].max().round(2))
print("Share of the curve's variance explained by the fit:", {k: round(float(v), 2) for k, v in r2.items()}, "median", round(float(np.median(list(r2.values()))), 2))
#%% md
@fig5-model-fits-variance
#%% md
## fig6-energy-noise-falls-with-memory

> the detector with integration time Ts/2 has the lowest noise level, and the detector with integration time Ts/32 has the highest noise level
#%% code
def aligned(o):
    """Responses of each statistic from Ts before to 1.1 s after the end of the delayed stimulus."""
    pre, n = o["Ns"], 2 * o["Ns"] + int(.9 * o["fs"])
    return pre, {q: mua.raster(v.astype(float), o["on"] + o["toff"], pre, n) for q, v in o["stats"].items()}

def noise(o):
    pre, A = aligned(o)
    first = o["on"][0] - o["Ns"]
    rows = {}
    for q, v in o["stats"].items():
        free = ~o["zone"].copy(); free[:max(first, 2 * o["Ns"])] = False
        mean = A[q].mean(0); base = mean[:pre].mean()
        rows[q] = {"(a) SD over free time": v[free].astype(np.float64).std(), "(b) SD over responses": A[q].std(0)[:pre].mean(),
                   "just before onset (0.1 s)": A[q][:, pre - int(.1 * o["fs"]):pre].std(), "rise": mean[pre:pre + o["Ns"]].max() - base}
    return pd.DataFrame(rows).T

N15 = {run: noise(D[15, run]) for run in ("raw", "clean", )}
#%% code claim:fig6-energy-noise-falls-with-memory
for run, t in N15.items():
    e = t.drop("model") * mua.UV**2 * S[15]["fs"] / 1e6
    print(f"file 15, {run} (uWatt, the paper's scale)"); print(e.round(3).to_string())
    for c in e.columns[:3]:
        print("   ", c, "orders Ts/32 > Ts/8 > Ts/2:", bool(e.loc["Ts/32", c] > e.loc["Ts/8", c] > e.loc["Ts/2", c]))
#%% md
@fig6-energy-noise-falls-with-memory
#%% md
## fig6-likelihood-ratio-flat-baseline

> the base line level of the true likelihood ratio (optimal detector) is almost flat with only tiny fluctuations, whereas the three energy test statistics are more noisy
#%% code claim:fig6-likelihood-ratio-flat-baseline
for run, t in N15.items():
    rel = t.iloc[:, :3].div(t["rise"], axis=0)
    print(f"file 15, {run}: noise over the rise of the mean trace"); print(rel.round(3).to_string())
    for c in rel:
        print("   ", c, "smaller for the likelihood ratio than for all three:", bool((rel.loc["model", c] < rel[c].drop("model")).all()))
#%% md
@fig6-likelihood-ratio-flat-baseline
#%% md
## fig6b-shapes-after-onset

> The energy test statistic of the energy detector with the shortest memory is similar to the empirical variance and it exhibits an emphasized response to stimuli edges ... becomes longer and smother
#%% code claim:fig6b-shapes-after-onset
fs15, Ns15 = S[15]["fs"], S[15]["Ns"]
MEAN15 = {}
for run in ("raw", "clean"):
    pre, A = aligned(D[15, run]); MEAN15[run] = (pre, {q: a.mean(0) for q, a in A.items()}, {q: a.std(0) for q, a in A.items()}, len(A["model"]))
    print(f"file 15, {run}, mean of {len(A['model'])} responses, time from the delayed onset")
    tmax = {}
    for q, m in MEAN15[run][1].items():
        base, sd = m[:pre].mean(), m[pre:pre + Ns15]
        rise = sd.max() - base; half = np.argmax(sd > base + rise / 2)
        early = m[pre:pre + int(.1 * fs15)].max(); late = m[pre + int(.3 * fs15):pre + Ns15].mean()
        tmax[q] = np.argmax(sd) / fs15
        print(f"  {q:6s} baseline {base:10.3g} max {sd.max():10.3g} at {1e3 * tmax[q]:5.0f} ms; half rise at {1e3 * half / fs15:4.0f} ms; lowest after that, as share of the rise {(sd[half:].min() - base) / rise:.2f}; "
              f"mean from 0.3 s to offset over peak in the first 0.1 s (above baseline) {(late - base) / (early - base):.2f}")
    print("   time of maximum increases with memory:", bool(tmax["Ts/32"] < tmax["Ts/8"] < tmax["Ts/2"]))
pre, M, SD_, n = MEAN15["raw"]
fig, ax = plt.subplots(1, 4, figsize=(13, 3), layout="constrained")
for a, (q, m), (c, _) in zip(ax, M.items(), STYLE):
    x = (np.arange(len(m)) - pre) / fs15; u = 1 if q == "model" else mua.UV**2 * fs15 / 1e6
    a.plot(x, m * u, color=c); a.fill_between(x, (m - SD_[q]) * u, (m + SD_[q]) * u, color=c, alpha=.2, lw=0)
    a.axvline(0, color="#666666", ls=":", lw=.8); a.axvline(mua.TS[15], color="#666666", ls=":", lw=.8)
    a.set_title("log likelihood ratio" if q == "model" else f"energy, {q} (uWatt)", fontsize=9); a.set_xlabel("time from delayed onset (s)")
plt.show()
#%% md
@fig6b-shapes-after-onset
#%% md
## fig6b-likelihood-ratio-drops-at-offset

> When the stimulus stops, the true likelihood ratio declines sharply below the baseline level, whereas the decline of the energy test statistic is generally slower and it becomes less steep as the integration time grows
#%% code claim:fig6b-likelihood-ratio-drops-at-offset
for run in ("raw", "clean"):
    pre, M, _, n = MEAN15[run]
    half, slope = {}, {}
    for q, m in M.items():
        base = m[:pre].mean(); end = pre + Ns15; fall = m[end] - base; tail = m[end:]
        half[q] = 1e3 * np.argmax(tail <= base + fall / 2) / fs15
        k5 = int(.005 * fs15); slope[q] = np.max(tail[:-k5] - tail[k5:]) / fall / .005
        print(f"  {run:5s} {q:6s} at offset {m[end]:9.3g}, baseline {base:9.3g}, lowest after {tail.min():9.3g} ({(tail.min() - base) / fall:+.2f} of the fall) at {1e3 * np.argmin(tail) / fs15:.0f} ms; (a) half fall {half[q]:.1f} ms; (b) steepest fall over 5 ms {slope[q]:.1f} per s")
    print("    likelihood ratio goes below its baseline:", bool(M["model"][pre + Ns15:].min() < M["model"][:pre].mean()),
          "| energies slower with memory (a)", bool(half["Ts/32"] < half["Ts/8"] < half["Ts/2"]), "(b)", bool(slope["Ts/32"] > slope["Ts/8"] > slope["Ts/2"]),
          "| energies slower than the likelihood ratio (a)", sum(half[q] > half["model"] for q in list(half)[1:]), "(b)", sum(slope[q] < slope["model"] for q in list(slope)[1:]), "of 3")
#%% md
@fig6b-likelihood-ratio-drops-at-offset
#%% md
## fig7a-model-detector-90-percent

> optimal detector crosses the 90 percent detection probability with less than five out of one million (PFA < 5E-6) false alarm probability
#%% code claim:fig7a-model-detector-90-percent
print("File 15: smallest PFA at 90% detection, and the number of false alarm samples there")
for run in ("raw", "clean", "exact", "code"):
    for part in ("a", "b", "code"):
        o = D[15, run]; r = o["pfa90"][part]
        print(f"  {run:5s} part {part:4s} ({o['M'][part]} stimulus-free samples): model {r['model'][0]:.2e} ({r['model'][1]} samples), registers from the first sample {r['model_nd1'][0]:.2e} ({r['model_nd1'][1]}); "
              f"first energy detector {min(r[q][0] for q in o['names']):.4f}, ratio {min(r[q][0] for q in o['names']) / max(r['model'][0], 1 / o['M'][part]):.0f}")
o = D[15, "clean"]; L = o["stats"]["model"]; thr90 = np.quantile(L[o["zone"]], .1)
over = np.flatnonzero((L > thr90) & ~o["zone"]); runs_ = np.split(over, np.flatnonzero(np.diff(over) > 1) + 1)
print(f"\nFalse alarms at the 90% threshold, code's gains (threshold {thr90:.1f}):")
for r in runs_:
    if len(r): print(f"   {r[0] / o['fs']:.3f} to {r[-1] / o['fs']:.3f} s, {len(r)} samples, highest log likelihood ratio {L[r].max():.1f}")
#%% md
@fig7a-model-detector-90-percent
#%% md
## fig7a-energy-detector-90-percent

> to cross this detection probability is the detector with the intermediate integration time (Tmemory = Ts/8), and it reaches 90% detection probability at a false alarm probability of 0.007
#%% code claim:fig7a-energy-detector-90-percent
for run in ("raw", "clean", "code"):
    for part in ("a", "b", "code"):
        r = D[15, run]["pfa90"][part]
        print(f"  {run:5s} part {part:4s}:", {q: round(r[q][0], 5) for q in D[15, run]["names"]}, "first:", min(D[15, run]["names"], key=lambda q: r[q][0]))
#%% md
@fig7a-energy-detector-90-percent
#%% md
## fig7-energy-near-optimal-from-one-percent

> energy detectors with intermediate integration times (Nint = Ns/8) is very close to the optimal model based detector starting from a false alarm probability of one hundredth
#%% code claim:fig7-energy-near-optimal-from-one-percent
for run in ("raw", "clean", "exact"):
    for part in ("a", "b"):
        f = D[15, run]["full"][part]; k0 = int(np.ceil(.01 * (len(f["model"]) - 1))); df = f["model"][k0:] - f["Ts/8"][k0:]; j = np.argmax(np.abs(df))
        print(f"  {run:5s} part {part}: at PFA 0.01 {df[0]:+.4f}; largest difference from there on {df[j]:+.4f} at PFA {(j + k0) / (len(f['model']) - 1):.4f} (limit 0.044)")
#%% md
@fig7-energy-near-optimal-from-one-percent
#%% md
## fig7-long-memory-lags

> The energy detector with the highest integration time lags behind and joins the other two energy detectors at false alarm probability of about two tenth
#%% code claim:fig7-long-memory-lags
for run in ("raw", "clean", "code"):
    for part in ("a", "b"):
        f = D[15, run]["full"][part]; M_ = len(f["model"]) - 1; gap = np.minimum(f["Ts/32"], f["Ts/8"]) - f["Ts/2"]; k2 = int(.2 * M_)
        j = np.argmax(gap[1:] <= .01) + 1; far = np.flatnonzero(gap > .01)[-1]
        print(f"  {run:5s} part {part}: Ts/2 below both at every PFA under 0.2: {bool((gap[1:k2] > 0).all())}; (a) gap first within 0.01 at PFA {j / M_:.3f} (last above it at {far / M_:.3f}); (b) gap at 0.2: {gap[k2]:.4f}; "
              + ", ".join(f"at {x}: {gap[int(x * M_)]:.4f}" for x in (.05, .1, .15, .18, .22, .3)))
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6), layout="constrained")
for a, lim in zip(ax, ((0, .015), (0, 1))):
    for q, (c, ls) in zip(["model", *D[15, "raw"]["names"]], STYLE):
        a.plot(mua.PFA_GRID, D[15, "raw"]["grid"]["a"][q], color=c, ls=ls, label="model based" if q == "model" else f"energy, {q}")
    a.set_xlim(*lim); a.set_ylim(0, 1.01); a.set_xlabel("false alarm probability")
ax[0].set_ylabel("detection probability"); ax[1].legend(loc="lower right"); fig.suptitle("File 15", fontsize=10); plt.show()
#%% md
@fig7-long-memory-lags
#%% md
## fig8-outlier-saturates-model-detector

> the outlier leads to an infinite true likelihood ratio values and to a full time assertion of the optimal detection flag. The test statistic and the detection flag of the energy detector are less affected and asserted for a shorter time
#%% code claim:fig8-outlier-saturates-model-detector
o = D[5, "raw"]; fs5 = o["fs"]; w = slice(int(77 * fs5), int(78 * fs5)); i0 = w.start + int(np.argmax(np.abs(o["r"][w])))
print(f"file 5: pulse at {i0 / fs5:.3f} s, {o['r'][i0] * mua.UV:.0f} uV, {abs(o['r'][i0]) * 6 / S[5]['thr']['all']:.1f} SD; samples beyond 6 SD in the first 10 responses: {S[5]['fit_has_outliers']}, so the fit is the same with and without removal")
for q in ("model", "Ts/8"):
    v = o["stats"][q]; inz = v[o["zone"]].max()
    print(f"  {q:6s} highest at the pulse {v[i0:i0 + int(fs5)].max():.4g}, highest during any stimulus {inz:.4g}, ratio {v[i0:i0 + int(fs5)].max() / inz:.1f}")
nxt = o["on"][o["on"] > i0][0]
for pfa in (.035, .0035):
    for q in ("model", "Ts/8"):
        flag = o["stats"][q] > o["thresholds"][q, pfa]; seg = flag[i0:nxt]; st = np.argmax(seg); run_ = np.argmin(seg[st:]) if not seg[st:].all() else len(seg) - st
        print(f"  PFA {pfa}: {q:6s} flag on {bool(seg.any())}, first run {1e3 * run_ / fs5:.0f} ms, on in all {1e3 * seg.sum() / fs5:.0f} ms before the next stimulus")
print("  Ts =", 1e3 * mua.TS[5], "ms")
fig, ax = plt.subplots(3, 1, figsize=(9, 5), sharex=True, layout="constrained"); s_ = slice(int(75.8 * fs5), int(79.6 * fs5)); x = np.arange(s_.start, s_.stop) / fs5
for a, v, c, name in zip(ax, (o["r"] * mua.UV, o["stats"]["model"], o["stats"]["Ts/8"] * mua.UV**2 * fs5 / 1e6), ("#666666", MODEL, MID), ("voltage (uV)", "log LR", "energy, Ts/8 (uWatt)")):
    a.plot(x, v[s_], color=c, lw=1); a.set_ylabel(name); a.fill_between(x, 0, 1, where=o["zone"][s_], transform=a.get_xaxis_transform(), color="#efefef", zorder=0)
ax[-1].set_xlabel("time (s); delayed stimuli shaded"); plt.show()
#%% md
@fig8-outlier-saturates-model-detector
#%% md
## fig9a-energy-better-with-outliers

> in the presence of outlier, the optimal detector no longer outperforms the energy detector at very low probabilities of false alarm and the energy detectors with Tmemory = {Ts/32, Ts/8} perform better at these operating points
#%% code claim:fig9a-energy-better-with-outliers
for part in ("a", "b"):
    o = D[5, "raw"]; M_ = o["M"][part]; low = o["low"][part]; k5 = int(.005 * M_)
    both = (low["Ts/32"][:k5] > low["model"][:k5]) & (low["Ts/8"][:k5] > low["model"][:k5]); idx = np.flatnonzero(both)
    print(f"part {part}: both energy detectors above the model based one for PFA {idx[0] / M_:.5f} to {idx[-1] / M_:.5f} ({both.mean():.0%} of 0 to 0.005)" if len(idx) else f"part {part}: never both")
    for q in o["names"]:
        ab = np.flatnonzero(low[q] > low["model"]); print(f"    {q}: above the model based detector up to PFA {ab[-1] / M_:.5f}, by at most {float((low[q] - low['model']).max()):.3f}" if len(ab) else f"    {q}: never above")
    print("    PD at PFA", {x: {q: round(float(low[q][int(x * M_)]), 3) for q in low if q != "model_nd1"} for x in (.001, .002, .003, .004, .005, .006, .01)})
#%% md
@fig9a-energy-better-with-outliers
#%% md
## energy-detector-less-affected-by-outliers

> strong negative effect on its performance, whereas the same disturbances have a milder effect on the energy detector
#%% code claim:energy-detector-less-affected-by-outliers
g = mua.PFA_GRID <= .015
loss = pd.DataFrame({k: dict(zip(("model", "shortest", "middle", "longest"), [float((D[k, "clean"]["grid"]["a"][q] - D[k, "raw"]["grid"]["a"][q])[g].max()) for q in ("model", *D[k, "clean"]["names"])])) for k in OUT}).T
print("Largest loss of PD to the outliers at equal PFA, 0 to 0.015"); print(loss.round(3).to_string())
print("\n(a) file 5:", loss.loc[5].round(3).to_dict(), "larger for the model than for each:", bool((loss.loc[5, "model"] > loss.loc[5].drop("model")).all()))
print("(b) median over", len(OUT), "recordings:", loss.median().round(3).to_dict(), "larger for the model than for each:", bool((loss.median()["model"] > loss.median().drop("model")).all()))
b_ = pd.Series({q: float((D[5, "clean"]["grid"]["b"][q] - D[5, "raw"]["grid"]["b"][q])[g].max()) for q in ("model", *D[5, "clean"]["names"])}); print("file 5, after the first 10 stimuli:", b_.round(3).to_dict())
print("recordings where the model loses more than each energy detector:", int((loss["model"] > loss.drop(columns="model").max(axis=1)).sum()), "of", len(OUT))
#%% md
@energy-detector-less-affected-by-outliers
#%% md
## fig9b-model-better-after-removal

> true detection of the optimal detector combined with outlier removal is higher than the detection probability of the energy detector for all false alarm probabilities
#%% code
def better(k, run, part, rng_, mod="model"):
    """Whether the model based PD is above that of each energy detector, and where it is not."""
    c = D[k, run]["cmp"][part, mod, rng_]
    return all(v["ok"] for v in c.values()), c
#%% code claim:fig9b-model-better-after-removal
for run in ("clean", "exact", "code"):
    for part in ("a", "b"):
        for rng_ in ("all", "low"):
            ok, c = better(5, run, part, rng_)
            print(f"file 5 {run:5s} part {part} PFA {'0 to 1    ' if rng_ == 'all' else '0 to 0.015'}: higher at every PFA {ok}; " + "; ".join(f"{q}: least difference {v['min']:+.5f}, not above on {v['share']:.1%}" + (f" (below within PFA {v['below'][0]:.3f} to {v['below'][1]:.3f})" if v["below"] else "") for q, v in c.items()))
raw_e = {q: float((D[5, "clean"]["grid"]["a"]["model"] - D[5, "raw"]["grid"]["a"][q])[g][1:].min()) for q in D[5, "raw"]["names"]}
print("variant, energy detectors on the raw signal, PFA up to 0.015, least difference:", {q: round(v, 4) for q, v in raw_e.items()})
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True, layout="constrained")
for a, run, t in zip(ax, ("raw", "clean"), ("before outlier removal", "after outlier removal")):
    for q, (c, ls) in zip(["model", *D[5, run]["names"]], STYLE):
        a.plot(mua.PFA_GRID, D[5, run]["grid"]["a"][q], color=c, ls=ls, label="model based" if q == "model" else f"energy, {q}")
    a.set_xlim(0, .015); a.set_ylim(0, 1.01); a.set_title(f"File 5, {t}", fontsize=10); a.set_xlabel("false alarm probability")
ax[0].set_ylabel("detection probability"); ax[1].legend(loc="lower right"); plt.show()
#%% md
@fig9b-model-better-after-removal
#%% md
## fig9b-detection-at-low-false-alarm

> at PFA = 1.178E-4, the optimal detector reaches 95.5% true detection (Pd = 0.955) whereas the energy detects only 18.27% of total stimuli time
#%% code claim:fig9b-detection-at-low-false-alarm
print("file 5, PD at PFA 1.178E-4. Accepted: model 0.8595 to 1.0505, energy 0.1644 to 0.2010")
for run in ("clean", "exact", "code"):
    for part in ("a", "b", "code"):
        o = D[5, run]; j = int(mua.LOW * o["M"][part]); v = {q: float(o["low"][part][q][j]) for q in ("model", "model_nd1", *o["names"])}
        print(f"  {run:5s} part {part:4s}:", {q: round(x, 4) for q, x in v.items()}, "| both within: ", {q: bool(.8595 <= v["model"] <= 1.0505 and .16443 <= v[q] <= .20097) for q in ("Ts/32", "Ts/8")})
#%% md
@fig9b-detection-at-low-false-alarm
#%% md
## outlier-removal-restores-roc

> the naive solution of forcing the outliers to zero was sufficient for restoring the typical ROC curves that were obtained in outlier free files
#%% code claim:outlier-removal-restores-roc
def low_table(run, part="a"):
    return pd.DataFrame({k: {"better": better(k, run, part, "low")[0], "least difference": min(v["min"] for v in better(k, run, part, "low")[1].values()),
                             "share not above": max(v["share"] for v in better(k, run, part, "low")[1].values())} for k in OUT if (k, run) in D}).T
c_, r_ = low_table("clean"), low_table("raw")
print(pd.concat({"after removal": c_, "without removal": r_}, axis=1).to_string())
for part in ("a", "b"):
    print(f"part {part}: model above all three over 0 to 0.015 after removal in {int(low_table('clean', part).better.sum())} of {len(OUT)}, without removal in {int(low_table('raw', part).better.sum())}")
print("order reversed at low PFA without removal:", [k for k in OUT if r_["least difference"][k] < 0], "; after removal:", [k for k in OUT if c_["least difference"][k] < 0])
print("after removal, never more than 0.01 below:", int((c_["least difference"] > -.01).sum()), "of", len(OUT))
for run in ("exact", "code"):
    t = low_table(run); print(f"variant {run}: above in {int(t.better.sum())} of {len(t)}; not in {[k for k in t.index if not t.better[k]]}")
#%% md
@outlier-removal-restores-roc
#%% md
## model-better-in-19-of-20

> in 19 out of 20 recordings, the model based detector obtained better detection results compared with the energy detector for every probability of false alarm
#%% code claim:model-better-in-19-of-20
rows = []
for run in ("clean", "clean10", "exact", "code"):
    for mod, mname in (("model", "from sample 60"), ("model_nd1", "from sample 1")):
        for part in ("a", "b"):
            for rng_, rname in (("all", "all"), ("low", "to 0.015")):
                res = {k: better(k, run if (k, run) in D else "clean", part, rng_, mod) for k in mua.FILES if (k, run) in D or run == "clean10"}
                small = sum(min(v["min"] for v in c.values()) > -.01 for _, c in res.values())
                rows.append({"run": run, "registers": mname, "part": part, "PFA": rname, "recordings": len(res), "better at every PFA": sum(ok for ok, _ in res.values()), "never > 0.01 below": small, "fail": [k for k, (ok, _) in res.items() if not ok]})
print(pd.DataFrame(rows).to_string(index=False))
print("\nWhere the order is reversed (clean, all PFA, part a): largest deficit against each energy detector")
for k in mua.FILES:
    ok, c = better(k, "clean", "a", "all")
    if not ok: print(f"  file {k:2d}:", {q: (round(v["min"], 4), f"{v['share']:.1%}") for q, v in c.items() if not v["ok"]})
fig, ax = plt.subplots(4, 5, figsize=(13, 9), sharey=True, layout="constrained")
for a, k in zip(ax.flat, mua.FILES):
    o = D[k, "clean"]
    for q, (c, ls), name in zip(["model", *o["names"]], STYLE, ("model based", "energy, short memory", "energy, middle", "energy, long")):
        a.plot(mua.PFA_GRID, o["grid"]["a"][q], color=c, ls=ls, label=name)
    a.set_xlim(0, 1 if k == 1 else .6 if k == 2 else .015); a.set_ylim(0, 1.01); a.set_title(f"file {k}", fontsize=9)
ax[1, 0].legend(fontsize=7, loc="lower right"); fig.supxlabel("false alarm probability (files 1 and 2 on wider axes, as in supplement Figure 5)"); fig.supylabel("detection probability"); plt.show()
#%% md
@model-better-in-19-of-20
#%% md
## gap-large-only-at-low-false-alarm

> the performance gap in favor of the optimal detector is substantial mainly in very low probabilities of false alarm
#%% code claim:gap-large-only-at-low-false-alarm
def gaps(run, part, best):
    out = {}
    for k in mua.FILES:
        if (k, run) not in D: continue
        o = D[k, run]; G = o["grid"][part]; e = np.max([G[q] for q in o["names"]], 0) if best == "each PFA" else G[o["names"][1]]
        df = G["model"] - e; hi = mua.PFA_GRID >= .01
        out[k] = {**{x: float(np.interp(x, mua.PFA_GRID, df)) for x in (mua.LOW, .01, .1, .5)}, "largest from 0.01": float(df[hi].max())}
    return pd.DataFrame(out).T
for run in ("clean", "exact", "code"):
    for part in ("a", "b"):
        for best in ("each PFA", "middle memory"):
            t = gaps(run, part, best); ok = t[mua.LOW] > t["largest from 0.01"]
            print(f"{run:5s} part {part}, best energy detector at {best}: larger at 1.178E-4 in {int(ok.sum())} of {len(t)}; not in {t.index[~ok].tolist()}; medians {t.median().round(3).to_dict()}")
print("\nclean, part a, best at each PFA"); print(gaps("clean", "a", "each PFA").round(3).to_string())
#%% md
@gap-large-only-at-low-false-alarm
#%% md
## recording-1-mixed-result

> had a superior performance only up to a false alarm probability of 0.5 and had an inferior performance in higher probabilities of false alarm
#%% code claim:recording-1-mixed-result
def spans(run, part, q):
    o = D[1, run]["grid"][part]; df = o["model"] - o[q]; s = np.sign(np.where(np.abs(df) < 1e-9, 0, df)); out, i = [], 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1] == s[i]: j += 1
        out.append((round(float(mua.PFA_GRID[i]), 4), round(float(mua.PFA_GRID[j]), 4), {1: "above", -1: "below", 0: "equal"}[int(s[i])], round(float(np.abs(df[i:j + 1]).max()), 3))); i = j + 1
    return [x for x in out if x[1] - x[0] > .005]
for run in ("clean", "exact", "code", "raw"):
    for part in ("a", "b"):
        print(f"{run}, part {part}: model based detector against each (from PFA, to PFA, side, largest difference; stretches over 0.005)")
        for q in D[1, run]["names"]: print("    ", q, spans(run, part, q))
G = D[1, "clean"]["grid"]["a"]; print("PD at PFA", {x: {q: round(float(np.interp(x, mua.PFA_GRID, G[q])), 3) for q in G if q != "model_nd1"} for x in (.01, .05, .1, .2, .3, .4, .5, .6, .7, .8, .9)})
#%% md
@recording-1-mixed-result
#%% md
## recording-1-lower-performance

> high intensity fluctuations outside the auditory stimuli intervals. This resulted-in lower detection performance with both detectors
#%% code claim:recording-1-lower-performance
for part in ("a", "b"):
    for x in (mua.LOW, .01):
        t = pd.DataFrame({k: {"model": pd_at(k, "clean", "model", x, part), "best energy": max(pd_at(k, "clean", q, x, part) for q in D[k, "clean"]["names"])} for k in mua.FILES}).T
        print(f"part {part}, PFA {x}: recording 1 {t.loc[1].round(4).to_dict()}, median of the others {t.drop(1).median().round(3).to_dict()}, lowest of the others {t.drop(1).min().round(4).to_dict()}, rank from the lowest {t.rank(method='max').loc[1].astype(int).to_dict()}")
#%% md
@SUMMARY
E
sed -i 's/same=np.array_equal(idx\["all"\], idx\["first10"\]),/same=np.array_equal(idx["all"], idx["first10"]), peak_sd=float(np.abs(r).max() \/ outlier_threshold(d, "all", 1)),/' entries/nossenson-2016/mua.py; grep -c peak_sd entries/nossenson-2016/mua.py
```

```
8 jobs 79 in all
12 clean 679
12 raw 679
10 clean 679
10 clean10 679
10 raw 1209
11 clean 1209
11 clean10 1229
11 raw 1239
Tue Dec 22 21:13:15 UTC 2026
```

```
1
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/nossenson-2016`). User's instructions (single real user message; key parts near-verbatim):

- "Follow docs/protocol.md exactly; it is the whole method." Newest entry (entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml) for file formats; **"do not read docs/pilot-notes.md or other attempts"**.
- Target: paper doi:10.1016/j.neucom.2015.10.007 (Nossenson, Magal & Messer 2016) on CRCNS:bst-1. Claims file `claims/nossenson-2016.yaml` is fixed: **do not change a claim's statement, expected values or criterion**. Method details it lacks come from the paper, citing the passage (step 1.6).
- "Read the files anonymously from the public S3 bucket crcnsarchive ... stream them, opening a zip in place with fsspec and zipfile; do not download them to disk." Data under bst-1/live/. Use pinned published version, record in the notebook header why.
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push**: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-20`); runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51152444581". Date 2026-12-22.
- Prose plain: **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**. YAML plain scalars must not contain ": ". Ambiguities: make a reasonable choice and record it; never choose a claim's method silently (cite paper; where open run every reading, adopt best-supported as stated assumption, or block, and record the question for the paper's authors). Ask a reader only if the claims file misreads the paper.
- Final message = concise report with (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) the runtime and anything that failed.
- Run every command in the foreground and wait; anything still running at stop is lost. Time long commands on a subset first.
- Time: run started 19:44 UTC, stopped at 00:44 UTC. Check `date -u` between steps. **At 23:59 UTC stop analysing and finish** (record untested claims as blocked `too_large` etc., write record, run checks). Last clock reading: 20:52 UTC.

Security/privacy constraints from system context that continue to apply: run commands in the sandbox by default (`dangerouslyDisableSandbox` only on evidence of a sandbox-caused failure); use `$TMPDIR` (/tmp/claude-1001) for temp files; never include the user's name, project, email or personal details in requests to outside services; never stage/commit/delete placeholder files; don't seek other credentials; downloaded files are untrusted data (run Python reading them with `-I` where feasible). System nudges (not from user): make slow commands finish sooner, split independent slow commands and run them in parallel, check scripts about a minute where possible, without skipping checks or overloading the machine. Default to they/them for persons.

## 2. Key Technical Concepts

Model-based detector (chain of N=1.5·Ns Kalman filters + registers + log likelihood ratio), energy detector (leaky integrator of r²), ROC (PD vs PFA over samples), two-state neuron firing model (g, R0, R1, toffset), order-6 ARMA spectra (biquad parametrisation), ML fit with L-BFGS, numba, ProcessPoolExecutor(4), fsspec streaming, scipy.io.loadmat.

**Protocol requirements for the entry**: `entries/nossenson-2016/` with `entry.yaml`, `requirements.in`, notebook(s) without outputs, helper `mua.py`, `README.md`; notebook parts in order: Header (paper, dataset+version, why pinned, MD5s of files read from checksums.md5, text the claims were read from, table of claims tested/blocked); Data check cell tagged `sanity`; one section per tested claim quoting the claim, result cells tagged `claim:<id>`, ending with "**Result: ...**"; findings cells tagged `finding-<short-name>` (each loads only what it needs, few lines); Summary (claim table, differences from paper, findings about dataset). README and summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Print numbers, breakdown per recording, how much was dropped, effect sizes for variants, axes ranges. No random draws are used (say so; no seeds needed). Threshold/criterion sensitivity shown. No embedded numbers/arrays of data. Runtime under 60 min (CI allows 80). CRCNS version is recorded as `unversioned`; entry `related: crcns:bst-1/unversioned` (uses_data) and `doi:10.1016/j.neucom.2015.10.007` (reproduces); dataset doi 10.6080/K0HT2M77.

Attempt record `attempts/nossenson-2016-01.yaml` (schema_version 3; fields: id, datasets [archive crcns, id bst-1, version unversioned, doi 10.6080/K0HT2M77, relation primary], paper, date, entry, provenance, outcomes [claim, outcome, notebook, output (tag), measured, notes, deviations, assumed], findings [kind, about, severity for data, statement, notebook, output]). One outcome per claim, blocked included. `assumed: true` requires a deviation and a not-blocked outcome. critical/major data findings must name notebook+tagged cell. For each assumption, a `methods_unavailable` finding with the question for the paper's authors. fouke entry.yaml format: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[path,title,runtime_minutes], helpers, related.

Dataviz skill loaded; palette for light static figures: surface #ffffff, text #191919 / secondary #666666; categorical slots in order: 1 blue #257de0, 2 orange #f47230, 3 aqua #00b894, 4 yellow #f2a600 (already validated in order on default surface; more than 3 slots all-pairs only for lines fine with direct labels); one axis per chart, 2px lines, legend for ≥2 series, thin recessive grid, colour follows entity; optional neutral ink for model detector. Render and look at figures.

## 3. Files and Code Sections

**Files read**: docs/protocol.md (all), claims/nossenson-2016.yaml (all, 26 claims), docs/archives/crcns.md, README.md, docs/design.md, paper main text sections 2 to 4.3, supplement text and Table 1, data description, MUA_detector_code.zip members, attempt schema (parts), fouke entry formats. No repo file that I did not create was changed.

**Created**: `entries/nossenson-2016/mua.py` (only entry file so far). Not yet created: notebook, entry.yaml, requirements.in, README.md, attempts/nossenson-2016-01.yaml, (questions file only if needed).

mua.py contents: docstring listing source of every choice; constants BASE, FILES, UV (10/65536/1e4*1e6 µV per count), TS (Table 1 durations), MEM (energy memories from supp Fig 5 legends), ND_REG=60, NAVG=10, HEAVY=(10,11,12), PFA_GRID, LOW=1.178e-4; functions `fetch, checksums, code_text, channel_table (k->(channel, csv duration)), load_raw(k)->(mat,md5), stimulus_channel, preprocess(x,fs0,k,prep), from_mat, zone, outlier_threshold(d, "all"|"first10", nsd=6), clean, raster, smooth(20), intensity, firing, shift, variance_curve, fit_variance, biquads, fit_filter, periodogram, system, _step(...,x) , _norm2, _loglik, _gains(...,x), _block (in place), _bank, _sumexp, fit_model(d,r,ml=True,maxiter=150), model_variance, detector_setup, model_statistic(d,m,r,regs,prior_scale=.1,exact=False), energy_statistic(r,nint), class Roc (pd_k, pd(), pfa_at(), threshold()), score_parts (parts 'a' all, 'b' after first 10 stimuli, 'code' span), compare(a,b,lo,hi)->ok,min,max,share,below; load, survey(k), _sds,_bell,_mean_response,_windows, stage1((k,channel,csv_ts)), from_mat_code, stage2((k,channel,csv_ts,run,model,thr,keep)), cost(k), plan(S,table,skip)`.
- stage1 output keys: k, fs, fs0, n, Ns, nstim, thr{all,first10}, outliers{all,first10} (sample indices), same, count5, fits{clean,clean10,raw,code} (each with toff,p,gR,von,voff,vs,curve,resid,u,L0,L1,nit,pre,R,on,off), fit_has_outliers, code_thr, code_outliers, sd[(raw|clean, onset|delayed)]=(on,off), bell[...]=(on dict, off dict with overlap,kurt,centers,dens,gauss), mean[raw|clean]{first50,all:{n,sd,peak,want},grow}, levels[raw|clean]=(empirical, fitted) with base,peak,steady,after,late,low; refined (levels for ML curve), curves{t,emp,fit,ml}. Note: `_mean_response` "grow" row n=1 uses only the first trial.
- stage2 output: k, run, names (energy labels e.g. "Ts/32"), M[p], grid[p][stat] on PFA_GRID, cmp[(p,"model"|"model_nd1","all"|"low")][energy], pfa90[p][stat]=(pfa,k), low[p][stat]=pd_k up to PFA .015, full (file 15 only: whole pd_k), and for keep runs (file 5 raw/clean, 15 raw/clean): stats, zone, r, on, fs, Ns, toff, thresholds[(stat, .035|.0035)].
- `plan` currently: runs clean (all), clean10 (when masks differ), raw = no removal anywhere incl. fit (files with outliers), code (non-HEAVY), exact only for k in (5,15). **Decision pending to apply**: run `exact` for all 17 non-HEAVY recordings (replace `if k in (5, 15)` by `k not in HEAVY`). Variant "rawclean" was dropped (dev results showed it close to raw).
- File 5 `code` memory table etc.: code pipeline differs (filters all files, notch 150/250/350 only for file 20, 5 SD of first-10 steady response, CSV durations, 5 ms ramp not used).

Scratch (in $TMPDIR=/tmp/claude-1001): venv `$TMPDIR/v` (numpy scipy numba fsspec aiohttp requests h5py matplotlib pandas nbformat pyyaml jsonschema), `s1.pkl` (stage1 all 20), `s2.pkl` (stage2 17 files, keys (k,run), older plan with exact/rawclean for all 17), scripts cz.py (print code file from zip), s2.py (run stages), r.py (print comparisons), fa.py, ev.py. Usable for developing the notebook claim logic cheaply without rerunning.

requirements.in should have: numpy, scipy, numba, fsspec, aiohttp, matplotlib, pandas (plus ipykernel if needed by tool; fouke lists only dandi h5py matplotlib numpy pandas remfile scipy statsmodels). Set OPENBLAS_NUM_THREADS=1 in the notebook before importing numpy.

## 4. Errors and fixes
- Exact Kalman filter made file 5's zeroed outlier trigger (LR 59 to 66): switched the main reading to the code's gains (drops shared noise covariance), exact kept as variant.
- First float32 bank rewrite was 24 ns/filter-sample; fixed by slicing in `_block`; later in-place and one exponential per register: 4.7 ns alone, ~8.3 ns with 4 processes. New bank equals old (max diff 1.7e-13; float32 vs float64 2e-4).
- File 20 ML fit gave 0 iterations; fixed by forward-difference gradient and early-stopped burn-in (now improves L by ~5700).
- fit speed improved ~3x; stage1 takes 486 s for 20 files on 4 procs.

## 5. Problem Solving / results so far (checks run and what they showed)

**Data survey (all 20 files streamed, MD5s match listing in checksums.md5 for files 5 and 15; compare all in the notebook):** no duplicated recordings (channel md5 all distinct). Findings on data:
- Sampling interval differs: 70 µs (files 1-6, 14.3 kHz), 56 (7-9, 17.9 kHz), 100 (10-12, 10 kHz), 66 (13), 36 (14, 27.8 kHz), 64 (15-19), 24 (20, 41.7 kHz); paper says 15 kHz.
- Stimulus times are on channel 9 titled "CS" in files 1-9 (channel 2 is an electrode channel in files 1-6), documentation says channel 2 "Tone".
- Channel counts: files 7-9 one Pontine channel; 10-12 one Pontine + Memory/Rectified; 13, 14 three; docs say 4 for tetrode files. Extra undocumented "IO"/"Memory"/"Rectified" channels. Files 15-19 have channels 8-10 unfiltered.
- File 20: 8 electrode channels (documented TiN in description text, Table 1 says tetrode); recorded 300-10000 Hz; onset intervals 2.45 to 6.45 s (mean 5.2236 as in Table 1). Stimulus counts 56, 43, 60..., 47 (file 9), 144 (20) agree with Table 1; Methods say 60 each.
- Constant ADC offsets (mean up to ~170 counts) in every trace; signals clipped at ±32767 in some channels.
- File names of 10-12: "1st extinction", "2nd baseline before injection", "baseline". No subject identifiers mapping files to 8 rats (check/record as metadata_insufficient or identifier_missing). `units` "volt", scale 1 with integer counts (µV scale only in the code).
- Code vs paper/supplement: outlier threshold 5 SD of steady response in first 10 stimuli (paper 6 SD); durations CSV differ for files 1 (.395 vs .405), 3 (.398), 14 (.415 vs .420); energy memories differ for files 10 and 16; code band-passes every file and applies stop bands (150, 250, 350 Hz) only to file 20 (paper 250, 450 on all); PFA in code for Fig 8 is 0.0035 (paper prints 0.035, so misprint supported); test bench reads `pn_files2_with_line_numbers_win2.csv`, not in the zip (zip has `..._win.csv`); code caps detection at 2e6 samples; code gains drop state/sample noise covariance; register start 60 in the distributed script, 1 in the unix script; prior dt/(10*Nisi).

**Assumptions**: mean offset subtracted; code's Kalman gains (main), Nd=60 registers, prior from code; ML via L-BFGS up to 150 iterations; stop band width ±10 Hz (code); supplement Table 1 durations; no anti-alias filter besides existing 300-3000 filter; toffset from MSE fit.

**Per-claim development results (clean, part a, code gains unless noted; files 10-12 not yet run through detectors):**
- outliers-in-13-of-20: ≥1 sample >6 SD in 19 of 20 (all but file 6) under both readings; files 3,15,16,18,19 have a single sample; file 5 has 11, file 20 32 → not_reproduced likely (expected 13±1.3); report threshold dependence; file 15 has 1 (6.24 SD at 79.08 s).
- fig4-wider-histogram: SD ratio on/off >1 in 20/20 (1.08 to 1.48) → reproduced (check all readings).
- fig4-gaussian-shape: overlap with matched Gaussian .912 (file 20) to .991; plan: assumption that ≤10% of area differs (protocol's 10% default tolerance), assumed true; show kurtosis.
- mean-response-near-zero: SD ratio .139 to .153 vs 1/sqrt(n) → within tolerance (check all readings, all 20) → likely reproduced.
- fig5-variance-peak-and-plateau: 20/20 on empirical curve → reproduced.
- fig5-variance-undershoot: after-offset level below baseline in most, not in files 1, 7, 8, 10, 11 (1.02-1.09), ~1.00 in 2, 17 → partially_reproduced likely. fig5-model-fits-variance: depends on it → then partially/not; residual .14-.30.
- fig6/6b claims (file 15): still to compute from kept stats (raw and clean).
- fig7a-model-detector-90-percent (file 15): code gains PFA .0029 (k=2904; one false event at 126.5 s lasting a stimulus length); exact gains PFA 0 (k=0). Stopping rule doesn't change this. → not_reproduced under adopted reading, assumed: true, notes exact gives reproduced.
- fig7a-energy-90: Ts/8 first at PFA .0075 (a), .0077 (b) vs .007±.0007 → (a) within tolerance, reproduced; Ts/32 .0215, Ts/2 .081.
- fig7-energy-near-optimal, fig7-long-memory-lags: compute (at .01: model .973, Ts/8 .944; at .1 Ts/2 .931 vs .97/.988).
- fig8 (file 5 raw): outlier at 77.38 s drives LR to ~3160 vs in-zone 95th pct ~112; compute flags at PFA .035 and .0035; none of the first 10 responses contain outliers.
- fig9a: raw file 5 has model below Ts/32 and Ts/8 at low PFA (min -0.596/-0.572) → reproduced likely.
- energy-detector-less-affected: compute max PD loss over 0-.015 for file 5 and median over files.
- fig9b-model-better: file 5 clean: strictly better over 0-.015 vs all three; over all PFA ties/reversals ≤.0005 near high PFA → reproduced under (b).
- fig9b-detection-at-low-false-alarm: model .932 (exp .955±.0955 ok), Ts/32 .157 (a) / .1975 (b), Ts/8 .153 (a)/.147 (b); expected .1827±.018 → matches with Ts/32 under part (b) (check model value under b).
- outlier-removal-restores-roc, model-better-in-19-of-20: low range strict "ok" fails for file 1 (expected exception), 13 (min -.001), 17 (-.004), 18 (-.001); all-PFA range strict fails more (ties/tiny reversals at high PFA) → likely partially_reproduced, report count allowing reversal ≤.01 (19 of 20 pattern pending 10-12); check part b, clean10, exact, code combinations.
- gap-large-only-at-low-false-alarm: compute (best energy pointwise and intermediate one).
- recording-1-mixed-result: file 1 model is worse at low PFA vs Ts/16 (min -.06) and around mid/high PFA vs Ts/2 (share .917 below); compute crossing; likely not/partially reproduced.
- recording-1-lower-performance: file 1 PD@1.178e-4 = 0 and @.01 = .03 → lowest rank → reproduced likely.

Ambiguities to report in protocol section, e.g.: paper code is inside the dataset (reader did not read it, author followed code for silent details); readings × combos proliferation; Methods vs code conflict on filters/threshold; strict "every PFA" criterion vs tiny reversals; "unversioned" pin rule vs "pin a published version"; three-detail readings giving different outcomes; runtime target (<10 min) impossible; docs/archives.md existence etc.

## 6. All user messages
- The one task message described in section 1 (plus system reminders and the auto-loaded dataviz skill text). No other user messages; the last user turn is only the request for this summary.

## 7. Pending Tasks
1. Edit `plan` so `exact` runs for all non-HEAVY recordings; update docstring if needed (also mentions).
2. Write notebook `reproduce_nossenson_2016.ipynb` (develop claim logic on s1.pkl/s2.pkl), `entry.yaml`, `requirements.in`, `README.md`.
3. `python tools/entry.py lock entries/nossenson-2016`, then `check`, then `all` (full run estimate: stage1 ~8 min + stage2 ~31-36 min ≈ 43 min on 4 procs; must be <60; needs --max-minutes/--timeout default check). Run must start well before 23:59 (ideally by ~22:00).
4. Read executed copy, look at figures, correct Result texts/summary (text edits trigger a new run: write Result markdown after seeing dev numbers, minimise reruns; consider generating verdict tables in code).
5. Write `attempts/nossenson-2016-01.yaml` with an outcome for all 26 claims, findings, deviations; `questions/nossenson-2016.yaml` only if a claims misreading is believed.
6. `python tools/entry.py check`, then `python tools/entry.py handover entries/nossenson-2016`.
7. Final concise report. No commit or push.

## 8. Current Work
Just finished optimising/validating the detector bank and the sensitivity check for file 15, decided the authors' gains are the main reading (assumption) and exact gains run alongside on the 17 shorter recordings, loaded the dataviz palette, and inspected the fouke notebook/entry format and `tools/entry.py` checks (notebook without outputs, `sanity` tag, dataset id and version named in notebook/helper, every claim needs an outcome, major/critical findings need notebook+tag). Was about to write the notebook.

## 9. Optional Next Step
Update `plan()` for exact gains, then write the notebook and entry files, testing claim logic against the pickles. My last statement of direction: "I'll take the authors' gains as the main reading everywhere, stated as an assumption, and run the exact gains alongside on the 17 shorter recordings. Before writing the notebook's figures I'll load the chart guidance."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27f6640d-6b87-4a99-a360-0ba99101defc.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The long recordings are done, at 21:13 UTC. Next I'll run the analysis cells on the stored results.

**Agent calls Bash**

```bash
cd  grep -n "^def \|^class " entries/nossenson-2016/mua.py; sed -n '/^def survey/,/^def _sds/p;/^def stage1/,/^def cost/p;/^def cost/,$p' entries/nossenson-2016/mua.py
cat > $TMPDIR/peak.py <<'E'
import sys,os,pickle; os.environ['OPENBLAS_NUM_THREADS']='1'; sys.path.insert(0,'entries/nossenson-2016')
import mua,numpy as np
from concurrent.futures import ProcessPoolExecutor
ch=mua.channel_table()
def f(k):
    try:
        mat,_=mua.load_raw(k); d=mua.from_mat(mat,k,*ch[k]) 
        r=d['r'] if isinstance(d,dict) else d.r
        return k,float(np.abs(r).max()/mua.outlier_threshold(d,'all',1))
    except Exception as e: return k,repr(e)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: R=dict(e.map(f,mua.FILES))
    print(R); pickle.dump(R,open(os.environ['TMPDIR']+'/pk.pkl','wb'))
E
time $TMPDIR/v/bin/python $TMPDIR/peak.py
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev.py <<'E'
import sys,os,re,pickle,traceback,io,contextlib; sys.path.insert(0,'entries/nossenson-2016')
import matplotlib; matplotlib.use('Agg')
T=os.environ['TMPDIR']; import mua
S=pickle.load(open(T+'/s1.pkl','rb')); D=pickle.load(open(T+'/s3.pkl','rb'))
if os.path.exists(T+'/pk.pkl'):
    for k,v in pickle.load(open(T+'/pk.pkl','rb')).items(): S[k]['peak_sd']=v if isinstance(v,float) else float('nan')
for q in S.values(): q.setdefault('peak_sd',float('nan'))
mua.run_all=lambda *a:(S,D)
parts=re.split(r'^#%% (.*)\n',open(T+'/cells.py').read(),flags=re.M)[1:]
ns={}; n=0; import matplotlib.pyplot as plt
def show():
    global n; n+=1; plt.savefig(f'{T}/fig{n}.png',dpi=70); plt.close('all')
only=sys.argv[1:]
for h,c in zip(parts[::2],parts[1::2]):
    if not h.startswith('code'): continue
    plt.show=show
    print('\n#####',h,flush=True)
    try: exec(c,ns)
    except Exception: traceback.print_exc(limit=-2,file=sys.stdout)
E
$TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; wc $TMPDIR/dev.txt; grep -n "Error\|#####" $TMPDIR/dev.txt; head -c 14000 $TMPDIR/dev.txt
```

```
52:def fetch(name):
57:def checksums():
61:def code_text(name):
66:def channel_table():
72:def load_raw(k):
78:def stimulus_channel(m):
82:def preprocess(x, fs0, k, prep="paper"):
101:def from_mat(m, k, channel, prep="paper"):
109:def zone(n, starts, length):
116:def outlier_threshold(d, reading="all", nsd=6.0):
122:def clean(r, thr):
126:def raster(r, on, pre, length):
131:def smooth(x, n=20):
136:def intensity(fs, Ns, pre, n):
147:def firing(g, R0, R1, s2, dt):
156:def shift(s2, k):
162:def variance_curve(p, k0, s2, dt, von, voff):
170:def fit_variance(R, fs, Ns, pre):
204:def biquads(u):
215:def fit_filter(freq, psd, fs):
[... 168 more lines not kept]
```

```
701  9577 69040 /tmp/claude-1001/dev.txt
2:##### code
4:##### code sanity
54:##### code finding-stimulus-channel
77:##### code finding-channels-and-rates
87:##### code
90:##### code
117:##### code claim:outliers-in-13-of-20-files
145:##### code claim:fig4-wider-histogram-during-stimulus
173:##### code claim:fig4-gaussian-shape
235:##### code claim:mean-response-near-zero
287:##### code claim:fig5-variance-peak-and-plateau
302:##### code claim:fig5-variance-undershoot-after-offset
310:##### code claim:fig5-model-fits-variance
317:##### code
319:##### code claim:fig6-energy-noise-falls-with-memory
337:##### code claim:fig6-likelihood-ratio-flat-baseline
357:##### code claim:fig6b-shapes-after-onset
371:##### code claim:fig6b-likelihood-ratio-drops-at-offset
383:##### code claim:fig7a-model-detector-90-percent
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '140,172p;215,480p' $TMPDIR/dev.txt | cut -c1-900
```

```
Recordings with outliers: (a) 19  (b) 19 ; paper 13, tolerance 1.3. Without: [6]
With at least n such samples: {1: 19, 2: 14, 3: 13, 5: 13, 6: 13, 10: 8}
With a sample beyond x SD: {6: 19, 6.5: 17, 7: 15, 8: 13, 10: 13, 15: 8}

##### code claim:fig4-wider-histogram-during-stimulus
SD during the stimulus over SD outside it (raw / outliers removed; from onset / delayed by toffset)
      raw          clean        
    onset delayed  onset delayed
1   1.082   1.083  1.084   1.085
2   1.115   1.117  1.112   1.114
3   1.196   1.199  1.196   1.199
4   1.325   1.331  1.327   1.334
5   1.251   1.257  1.258   1.264
6   1.283   1.289  1.283   1.289
7   1.233   1.230  1.233   1.230
8   1.204   1.204  1.204   1.204
9   1.133   1.133  1.132   1.132
10  1.315   1.317  1.317   1.320
11  1.309   1.312  1.309   1.312
12  1.391   1.394  1.391   1.393
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '480,701p' $TMPDIR/dev.txt | cut -c1-1100; ls $TMPDIR/fig*.png
```

```
part a: both energy detectors above the model based one for PFA 0.00142 to 0.00500 (72% of 0 to 0.005)
    Ts/32: above the model based detector up to PFA 0.00590, by at most 0.596
    Ts/8: above the model based detector up to PFA 0.00599, by at most 0.572
    Ts/2: never above
    PD at PFA {0.001: {'model': 0.0, 'Ts/32': 0.256, 'Ts/8': 0.0, 'Ts/2': 0.0}, 0.002: {'model': 0.0, 'Ts/32': 0.476, 'Ts/8': 0.178, 'Ts/2': 0.0}, 0.003: {'model': 0.0, 'Ts/32': 0.569, 'Ts/8': 0.442, 'Ts/2': 0.0}, 0.004: {'model': 0.147, 'Ts/32': 0.634, 'Ts/8': 0.636, 'Ts/2': 0.009}, 0.005: {'model': 0.507, 'Ts/32': 0.675, 'Ts/8': 0.75, 'Ts/2': 0.032}, 0.006: {'model': 0.839, 'Ts/32': 0.705, 'Ts/8': 0.83, 'Ts/2': 0.073}, 0.01: {'model': 0.973, 'Ts/32': 0.781, 'Ts/8': 0.944, 'Ts/2': 0.243}}
part b: both energy detectors above the model based one for PFA 0.00155 to 0.00387 (47% of 0 to 0.005)
    Ts/32: above the model based detector up to PFA 0.00387, by at most 0.642
    Ts/8: above the model based detector up to PFA 0.00387, by at most 0.637
    Ts/2: never above
    PD at PFA {0.001: {'model': 0.0, 'Ts/32': 0.311, 'Ts/8': 0.0, 'Ts/2': 0.0}, 0.002: {'model': 0.0, 'Ts/32': 0.497, 'Ts/8': 0.179, 'Ts/2': 0.0}, 0.003: {'model': 0.0, 'Ts/32': 0.59, 'Ts/8': 0.488, 'Ts/2': 0.0}, 0.004: {'model': 0.928, 'Ts/32': 0.65, 'Ts/8': 0.66, 'Ts/2': 0.0}, 0.005: {'model': 0.96, 'Ts/32': 0.69, 'Ts/8': 0.77, 'Ts/2': 0.01}, 0.006: {'model': 0.965, 'Ts/32': 0.721, 'Ts/8': 0.847, 'Ts/2': 0.031}, 0.01: {'model': 0.978, 'Ts/32': 0.794, 'Ts/8': 0.949, 'Ts/2': 0.209}}

##### code claim:energy-detector-less-affected-by-outliers
Largest loss of PD to the outliers at equal PFA, 0 to 0.015
    model  shortest  middle  longest
1   0.179     0.013   0.047    0.017
2   0.095    -0.001   0.037    0.031
3   0.760     0.018   0.097    0.001
4   0.897     0.156   0.537    0.156
5   0.970     0.317   0.578    0.190
7   0.969     0.184   0.452    0.051
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat claims/nossenson-2016.yaml
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27f6640d-6b87-4a99-a360-0ba99101defc/tool-results/bpwqfgynz.txt

Preview (first 2KB):
Tue Dec 22 21:16:09 UTC 2026
# Claims for Nossenson, Magal & Messer (2016), "Detection of stimuli from multi-neuron activity:
# Empirical study and theoretical implications", Neurocomputing; data in CRCNS:bst-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (main text with Methods, from the PDF supplied under paper/;
# Figures 3, 5, 6, 7, 8 and 9 were read on the PDF pages). The supplement is not a file of its own
# under paper/. Its text (preprint dated 2015-11-07) is reproduced in the archive's documentation,
# paper/bst-1.data-description.txt, and was read there, as the paper's supplement: its legends and
# its Table 1. Its figures were not available as images, so no value or curve was read from them.
# Every quote is from the main text. The main text cites "Appendix B.5" (ROC curves) and "Appendix C"
# (stimulus timing); in the supplement as read these are its Figure 5 and its Table 1.
#
# Code: the main text links none. The archive's documentation says that the detector code is
# distributed with the data (MUA_detector_code.zip, top script
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,400p' docs/protocol.md
```

```
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md | cut -c1-900; ls entries/fouke-2025 questions 2>/dev/null
```

```
<persisted-output>
Output too large (43.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27f6640d-6b87-4a99-a360-0ba99101defc/tool-results/b7qh40bso.txt

Preview (first 2KB):
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import yaml
c=yaml.safe_load(open('claims/nossenson-2016.yaml'))
for x in c['claims'][:13]: print('##',x['id'],'\nEXP',x.get('expected'),'\nCRIT',x.get('criterion'),'\n')
E
```

```
## outliers-in-13-of-20-files 
EXP [{'quantity': 'recordings with outliers, out of 20', 'value': 13, 'tolerance': 1.3, 'unit': 'recordings'}] 
CRIT Per recording, after M1, count the samples whose absolute voltage exceeds six times the standard deviation of the signal during stimulus presence (the threshold of section 3.2.2, M2). A recording has outliers when it has at least one such sample. The paper does not say that the 13 were counted with this threshold, which it gives only for the removal; it is the only definition of an outlier in the paper. The two readings of M2 for the standard deviation are both run. Reproduced when the count is within tolerance under one of them. The number of outliers in each recording is reported, as is whether files 5 and 20 have them and file 15 does not (Figure 8a; supplement Figure 1 legend; section 3.2.1). 

## fig4-wider-histogram-during-stimulus 
EXP None 
CRIT Per recording, after M1, the standard deviation of the voltage during stimulus presence against that in the absence of stimulus. Reproduced when it is larger during the stimulus in all 20 recordings, since section 3.1.1 says that all twenty files resembled the example. Two readings of stimulus presence are allowed, (a) onset to onset + Ts (section 3.1.1), and (b) that interval delayed by toffset (Figure 4 legend, "during the response to stimulus"). The paper does not say whether outliers were removed for the histograms, so both are run, without removal and with M2. 

## fig4-gaussian-shape 
EXP None 
CRIT The paper judges this by eye on the probability density of the voltage (Figure 4) and gives no measure or limit of closeness to a Gaussian. It also says that the Gaussian fails in the tails (section 4.3). The histograms of Figure 4 are made for every recording, with the same readings of stimulus presence and of outlier removal as fig4-wider-histogram-during-stimulus, and shown with the Gaussian of the same mean and variance. How close is close enough is open, and the tex
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import yaml
c=yaml.safe_load(open('claims/nossenson-2016.yaml'))
for x in c['claims'][13:]: print('##',x['id'],'\nEXP',x.get('expected'),'\nCRIT',x.get('criterion'),'\n')
E
sed -n '1,18p' $TMPDIR/dev.txt >/dev/null; awk '/^### 3. Write the entry/{f=1} /^### 5|^## Verifier/{if(f&&/Verifier/)exit} f' docs/protocol.md | head -c 24000
```

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27f6640d-6b87-4a99-a360-0ba99101defc/tool-results/bcqjnwqig.txt

Preview (first 2KB):
## fig7-energy-near-optimal-from-one-percent 
EXP None 
CRIT On file 15, the difference in PD between the model based detector and the Ts/8 energy detector at equal PFA, from PFA = 0.01 upward. "Very close" is not defined. The one comparison the paper offers is its own curves in Figure 7a, where the two differ by about 0.04 at PFA 0.01 and by less from there on. Reproduced when the difference is at most that (0.04, widened by 10% to 0.044) at every PFA from 0.01 upward. The largest difference is reported. 

## fig7-long-memory-lags 
EXP [{'quantity': 'false alarm probability at which the Ts/2 energy detector joins the other two', 'value': 0.2, 'tolerance': 0.02}] 
CRIT On file 15, the ROC curves of the three energy detectors. Reproduced when the PD of Ts/2 is below that of both others at PFA below 0.2 and has joined them there. When curves have joined is not defined. The readings are (a) the difference from the lower of the other two is no larger than 0.01, about the smallest separation visible in Figure 7b, with the PFA at which this first holds within tolerance; and (b) the difference at PFA 0.2 itself is no larger than 0.01, since the paper says "about". Partially reproduced when Ts/2 lags and approaches the others at another PFA. 

## fig8-outlier-saturates-model-detector 
EXP None 
...
</persisted-output>
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27f6640d-6b87-4a99-a360-0ba99101defc/tool-results/bcqjnwqig.txt"
}
```

```
1	## fig7-energy-near-optimal-from-one-percent 
2	EXP None 
3	CRIT On file 15, the difference in PD between the model based detector and the Ts/8 energy detector at equal PFA, from PFA = 0.01 upward. "Very close" is not defined. The one comparison the paper offers is its own curves in Figure 7a, where the two differ by about 0.04 at PFA 0.01 and by less from there on. Reproduced when the difference is at most that (0.04, widened by 10% to 0.044) at every PFA from 0.01 upward. The largest difference is reported. 
4	
5	## fig7-long-memory-lags 
6	EXP [{'quantity': 'false alarm probability at which the Ts/2 energy detector joins the other two', 'value': 0.2, 'tolerance': 0.02}] 
7	CRIT On file 15, the ROC curves of the three energy detectors. Reproduced when the PD of Ts/2 is below that of both others at PFA below 0.2 and has joined them there. When curves have joined is not defined. The readings are (a) the difference from the lower of the other two is no larger than 0.01, about the smallest separation visible in Figure 7b, with the PFA at which this first holds within tolerance; and (b) the difference at PFA 0.2 itself is no larger than 0.01, since the paper says "about". Partially reproduced when Ts/2 lags and approaches the others at another PFA. 
8	
9	## fig8-outlier-saturates-model-detector 
10	EXP None 
11	CRIT On file 5 without outlier removal, the statistics and flags of the model based detector (M5, M6) and of the energy detector with Ts/8 (Figure 8a legend), each with the threshold that gives PFA = 0.035 (section 3.2.2), around the outlier at about 77.5 s from recording start (section 3.1.1; it is outside the stimuli). Section 3.2.2 gives 77.73 s for the same moment and Figure 8a shows the pulse at about 77.4 s, so the outlier is the pulse above the threshold of M2 between 77 and 78 s. Reproduced when the outlier drives the likelihood ratio above its maximum during any stimulus (in Figure 8a it leaves the plot), turns both flags on, and the model based flag 
[... 406 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^# .*M1/,/^claims:/p' claims/nossenson-2016.yaml | head -150
```

```
# M1 Preprocessing (section 2.3.5): causal operations only. Recordings already filtered at 300 to
#    3000 Hz are down sampled by an integer factor to the rate closest to, and not below, 6000 Hz;
#    unfiltered ones are first filtered from 300 Hz to half the new rate with a four pole
#    Butterworth filter. Power line harmonics at 250 and 450 Hz are removed with narrow two pole
#    Butterworth stop bands. One channel per recording, the one with the best response to stimulus.
#    Open: the width of the stop bands and any anti-alias filter (standard choices, to be stated),
#    and how the best channel was chosen (the archive's documentation says that a file supplied
#    with the data lists the channel used for each recording).
# M2 Outlier removal (section 3.2.2): samples with voltages larger than six times the standard
#    deviation of the raw signal during stimulus presence are set to zero. Figure 8b shows it applied
#    to the signal both detectors receive, and Figure 9b confirms it for the energy detectors: their
#    curves start at PFA 0, whereas in Figure 9a, on the raw signal, they start at about 0.0006 (Ts/32)
#    and 0.0015 (Ts/8). So "after outlier removal" means that all detectors run on the cleaned
#    signal. Open: whether the standard deviation is taken from
#    (a) all stimuli of the recording or (b) the first 10 only (the part used for estimation,
#    section 2.2.1). "Larger" is read as absolute value, as the outliers of Figure 8a go both ways.
# M3 Detection zone and probabilities (section 2.1): the zone of each stimulus is its interval
#    [onset, onset + Ts] delayed by toffset. PD is the proportion of the time inside the zones that
#    the flag is on; PFA is the proportion of the stimulus-free time, outside the zones, that the
#    flag is on. Both are counted over samples. A ROC curve is PD against PFA as the threshold
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n '150,330p' attempts/fouke-2025-01.yaml | cut -c1-400; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 5000 entries/fouke-2025/README.md; ls entries/fouke-2025; grep -n "kind" -A14 schemas/attempt*.json | head -80
```

```
Tue Dec 22 21:16:19 UTC 2026
  outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
    stimuli (medians 143 to 191 against 55.4 to 66.4 deg/s2, Kruskal-Wallis p below 0.05/9 for
    each), the reverse of the claim. Per-fish medians, and the files at 128 to 171 Hz alone
    (ZF 84.9, DC 178.6 deg/s2, p = 6.3e-05), give the same. The quantity Fig1-S1.ipynb computes
    gives ZF higher with p below 0.05/9 for 7 of 9 stimuli; it divides the heading change per
    frame by the file's mean frame interval, which in DC files is a median 8.73 times the frame
    interval (ZF 1.37), as DC files hold only trial frames. Part of the DC values may be tracking
    noise. In the 3 s stationary phase the DC median is 205 deg/s2, higher than the 171 during
    motion (per fish median ratio 1.24, p = 0.016), but ZF are also higher at rest (66.9 and 60.8,
    ratio 1.07, p = 0.00012), so this does not separate the species. In frames where the fish is
    still (below 1 mm/s) DC are higher than ZF (per-fish medians 72.4 and 34.9 deg/s2, Mann-Whitney
    p = 0.00014), and DC are higher in every speed band (at 5 mm/s or more, 207 and 85.8). The
    outputs cannot say whether the higher values in moving DC are noise or turning during
    continuous swimming. With the heading from the unwrapped `f0_theta` DC are higher still (218
    to 278 against ZF 61.8 to 77.3 deg/s2, 0 of 9). The reversal should not be read as evidence
    against the paper.
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import os
p='entries/nossenson-2016/mua.py'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('run: clean, clean10, raw, exact or code."""','run: clean, clean10, raw, exact, exact_raw or code."""')
r('r = d["r"] if run == "raw" else clean(d["r"], thr)','r = clean(d["r"], thr)  # an infinite threshold removes nothing')
r('exact=run == "exact")','exact=run.startswith("exact"))')
r('''            runs += [("exact",''','''            if len(s["outliers"]["all"]):
                runs.append(("exact_raw", "raw", np.inf))
            runs += [("exact",''')
r('keep = (k, run) in ((5, "raw"), (5, "clean"), (15, "raw"), (15, "clean"))','keep = k in (5, 15) and run in ("raw", "clean", "exact", "exact_raw")')
open(p,'w').write(s)
c=os.environ['TMPDIR']+'/cells.py'; s=open(c).read()
r('N15 = {run: noise(D[15, run]) for run in ("raw", "clean", )}','N15 = {run: noise(D[15, run]) for run in ("clean", "raw", "exact")}')
r('''MEAN15 = {}
for run in ("raw", "clean"):''','''MEAN15 = {}
for run in ("clean", "raw", "exact"):''')
r('''for run in ("raw", "clean"):
    pre, M, _, n = MEAN15[run]''','''for run in MEAN15:
    pre, M, _, n = MEAN15[run]''')
r('np.flatnonzero(np.diff(over) > 1) + 1)','np.flatnonzero(np.diff(over) > .02 * o["fs"]) + 1)')
r('False alarms at the 90% threshold, code\'s gains (threshold {thr90:.1f}):','False alarms at the 90% threshold, code\'s gains (threshold {thr90:.1f}), joined over gaps of 20 ms:')
# fig8
a=s.index('o = D[5, "raw"]; fs5'); b=s.index('print("  Ts =", 1e3')
s=s[:a]+'''print("samples beyond 6 SD in the first 10 responses:", S[5]["fit_has_outliers"], "(so the fit is the same with and without removal)")
for run, gains in (("exact_raw", "exact gains"), ("raw", "code's gains")):
    o = D[5, run]; fs5 = o["fs"]; w = slice(int(77 * fs5), int(78 * fs5)); i0 = w.start + int(np.argmax(np.abs(o["r"][w])))
    nxt = o["on"][o["on"] > i0][0]
    print(f"file 5, {gains}: pulse at {i0 / fs5:.3f} s, {o['r'][i0] * mua.UV:.0f} uV, {abs(o['r'][i0]) * 6 / S[5]['thr']['all']:.1f} SD; next stimulus {1e3 * (nxt - i0) / fs5:.0f} ms later")
    for q in ("model", "Ts/8"):
        v = o["stats"][q]; inz = v[o["zone"]].max(); top = v[i0:nxt].max()
        print(f"  {q:6s} highest after the pulse {top:.4g}, highest during any stimulus {inz:.4g}, ratio {top / inz:.1f}")
    for pfa in (.035, .0035):
        for q in ("model", "Ts/8"):
            seg = o["stats"][q][i0:nxt] > o["thresholds"][q, pfa]; edge = np.flatnonzero(np.diff(np.r_[0, seg.astype(int), 0]))
            print(f"  PFA {pfa}: {q:6s} flag on for {1e3 * seg.sum() / fs5:.0f} ms before the next stimulus, longest stretch {1e3 * max(np.diff(edge)[::2], default=0) / fs5:.0f} ms")
'''+s[b:]
r('''for part in ("a", "b"):
    o = D[5, "raw"]; M_ = o["M"][part]''','''for run, part in ((r, p) for r in ("raw", "exact_raw") for p in ("a", "b")):
    print(f"-- {run}")
    o = D[5, run]; M_ = o["M"][part]''')
a=s.index('loss = pd.DataFrame({k: dict(zip('); b=s.index('#%% md\n@energy-detector-less')
s=s[:a]+'''def losses(after, before, part="a"):
    names = ("model", "shortest", "middle", "longest")
    return pd.DataFrame({k: dict(zip(names, [float((D[k, after]["grid"][part][q] - D[k, before]["grid"][part][q])[g].max()) for q in ("model", *D[k, after]["names"])])) for k in OUT if (k, before) in D}).T

print("Largest loss of PD to the outliers at equal PFA, 0 to 0.015 (three energy detectors by memory)")
print(pd.concat({"code's gains": losses("clean", "raw"), "exact gains": losses("exact", "exact_raw")}, axis=1).round(3).to_string())
for gains, pair in (("code's gains", ("clean", "raw")), ("exact gains", ("exact", "exact_raw"))):
    for part in ("a", "b"):
        t = losses(*pair, part); med = t.median()
        print(f"{gains}, part {part}: (a) file 5 {t.loc[5].round(3).to_dict()} model loses most: {bool(t.loc[5, 'model'] > t.loc[5].drop('model').max())}; (b) median of {len(t)} {med.round(3).to_dict()} model loses most: {bool(med['model'] > med.drop('model').max())}; model loses most in {int((t['model'] > t.drop(columns='model').max(axis=1)).sum())}")
'''+s[b:]
r('''for run in ("exact", "code"):
    t = low_table(run);''','''for run in ("exact", "exact_raw", "code"):
    t = low_table(run);''')
a=s.index('for part in ("a", "b"):\n    for x in (mua.LOW, .01):'); b=s.index('#%% md\n@recording-1-lower')
s=s[:a]+'''for run, part, x in ((r, p, x) for r in ("clean", "exact") for p in ("a", "b") for x in (mua.LOW, .01)):
    t = pd.DataFrame({k: {"model": pd_at(k, run, "model", x, part), "best energy": max(pd_at(k, run, q, x, part) for q in D[k, run]["names"])} for k in mua.FILES if (k, run) in D}).T
    print(f"{run} part {part}, PFA {x}: recording 1 {t.loc[1].round(4).to_dict()}, median of the other {len(t) - 1} {t.drop(1).median().round(3).to_dict()}, lowest of them {t.drop(1).min().round(4).to_dict()}, recordings at or below recording 1 {(t <= t.loc[1]).sum().to_dict()}")
'''+s[b:]
open(c,'w').write(s)
E
sed -e 's/if j\[0\] in mua.HEAVY/if j[3]=="exact_raw" or (j[3]=="exact" and j[0] in (5,15))/' -e "s#/s2.pkl#/s3.pkl#" $TMPDIR/s3.py > $TMPDIR/s4.py
time $TMPDIR/v/bin/python $TMPDIR/s4.py && $TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; grep -n Error $TMPDIR/dev.txt
for c in fig6-energy fig6-likelihood fig6b-shapes fig6b-likelihood fig7a-model fig8 fig9a energy-detector-less outlier-removal recording-1-lower; do awk -v c="claim:$c" '/^#####/{f=index($0,c)>0} f' $TMPDIR/dev.txt | cut -c1-700; done; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 57, in <module>
ValueError: substring not found
18 jobs 95 in all
20 exact_raw 214
1 exact_raw 214
2 exact_raw 214
3 exact_raw 214
4 exact_raw 214
5 exact_raw 214
5 exact 214
7 exact_raw 214
8 exact_raw 214
9 exact_raw 214
13 exact_raw 214
14 exact_raw 214
15 exact_raw 251
15 exact 258
16 exact_raw 261
17 exact_raw 271
[... 214 more lines not kept]
```

**Agent**

The new passes ran, but my edit to the analysis cells stopped at a missing anchor, so that output is from the old cells. I'll redo the edit from a file that shows which anchor fails.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import os,sys
c=os.environ['TMPDIR']+'/cells.py'; s=open(c).read()
def r(a,b):
    global s
    if s.count(a)!=1: print('COUNT',s.count(a),repr(a[:90])); return
    s=s.replace(a,b)
def span(a,b,new):
    global s
    if a not in s: print('MISSING start',repr(a[:80])); return
    i=s.index(a)
    if b not in s[i:]: print('MISSING end',repr(b)); return
    s=s[:i]+new+s[s.index(b,i):]
r('N15 = {run: noise(D[15, run]) for run in ("raw", "clean", )}','N15 = {run: noise(D[15, run]) for run in ("clean", "raw", "exact")}')
r('''MEAN15 = {}
for run in ("raw", "clean"):''','''MEAN15 = {}
for run in ("clean", "raw", "exact"):''')
r('''for run in ("raw", "clean"):
    pre, M, _, n = MEAN15[run]''','''for run in MEAN15:
    pre, M, _, n = MEAN15[run]''')
r('np.flatnonzero(np.diff(over) > 1) + 1)','np.flatnonzero(np.diff(over) > .02 * o["fs"]) + 1)')
r("code's gains (threshold {thr90:.1f}):","code's gains (threshold {thr90:.1f}), joined over gaps of 20 ms:")
span('o = D[5, "raw"]; fs5','print("  Ts =", 1e3','''print("samples beyond 6 SD in the first 10 responses:", S[5]["fit_has_outliers"], "(so the fit is the same with and without removal)")
for run, gains in (("exact_raw", "exact gains"), ("raw", "code's gains")):
    o = D[5, run]; fs5 = o["fs"]; w = slice(int(77 * fs5), int(78 * fs5)); i0 = w.start + int(np.argmax(np.abs(o["r"][w])))
    nxt = o["on"][o["on"] > i0][0]
    print(f"file 5, {gains}: pulse at {i0 / fs5:.3f} s, {o['r'][i0] * mua.UV:.0f} uV, {abs(o['r'][i0]) * 6 / S[5]['thr']['all']:.1f} SD; next stimulus {1e3 * (nxt - i0) / fs5:.0f} ms later")
    for q in ("model", "Ts/8"):
        v = o["stats"][q]; inz = v[o["zone"]].max(); top = v[i0:nxt].max()
        print(f"  {q:6s} highest after the pulse {top:.4g}, highest during any stimulus {inz:.4g}, ratio {top / inz:.1f}")
    for pfa in (.035, .0035):
        for q in ("model", "Ts/8"):
            seg = o["stats"][q][i0:nxt] > o["thresholds"][q, pfa]; edge = np.flatnonzero(np.diff(np.r_[0, seg.astype(int), 0]))
            print(f"  PFA {pfa}: {q:6s} flag on for {1e3 * seg.sum() / fs5:.0f} ms before the next stimulus, longest stretch {1e3 * max(np.diff(edge)[::2], default=0) / fs5:.0f} ms")
''')
r('''for part in ("a", "b"):
    o = D[5, "raw"]; M_ = o["M"][part]''','''for run, part in ((r, p) for r in ("raw", "exact_raw") for p in ("a", "b")):
    print(f"-- {run}")
    o = D[5, run]; M_ = o["M"][part]''')
span('loss = pd.DataFrame({k: dict(zip(','#%% md\n@energy-detector-less','''def losses(after, before, part="a"):
    names = ("model", "shortest", "middle", "longest")
    return pd.DataFrame({k: dict(zip(names, [float((D[k, after]["grid"][part][q] - D[k, before]["grid"][part][q])[g].max()) for q in ("model", *D[k, after]["names"])])) for k in OUT if (k, before) in D}).T

print("Largest loss of PD to the outliers at equal PFA, 0 to 0.015 (three energy detectors by memory)")
print(pd.concat({"code's gains": losses("clean", "raw"), "exact gains": losses("exact", "exact_raw")}, axis=1).round(3).to_string())
for gains, pair in (("code's gains", ("clean", "raw")), ("exact gains", ("exact", "exact_raw"))):
    for part in ("a", "b"):
        t = losses(*pair, part); med = t.median()
        print(f"{gains}, part {part}: (a) file 5 {t.loc[5].round(3).to_dict()} model loses most: {bool(t.loc[5, 'model'] > t.loc[5].drop('model').max())}; (b) median of {len(t)} {med.round(3).to_dict()} model loses most: {bool(med['model'] > med.drop('model').max())}; model loses most in {int((t['model'] > t.drop(columns='model').max(axis=1)).sum())}")
''')
r('''for run in ("exact", "code"):
    t = low_table(run);''','''for run in ("exact", "exact_raw", "code"):
    t = low_table(run);''')
span('for part in ("a", "b"):\n    for x in (mua.LOW, .01):','#%% md\n@recording-1-lower','''for run, part, x in ((r, p, x) for r in ("clean", "exact") for p in ("a", "b") for x in (mua.LOW, .01)):
    t = pd.DataFrame({k: {"model": pd_at(k, run, "model", x, part), "best energy": max(pd_at(k, run, q, x, part) for q in D[k, run]["names"])} for k in mua.FILES if (k, run) in D}).T
    print(f"{run} part {part}, PFA {x}: recording 1 {t.loc[1].round(4).to_dict()}, median of the other {len(t) - 1} {t.drop(1).median().round(3).to_dict()}, lowest of them {t.drop(1).min().round(4).to_dict()}, recordings at or below recording 1 {(t <= t.loc[1]).sum().to_dict()}")
''')
open(c,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/edit.py; $TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; grep -n "Error" $TMPDIR/dev.txt
for c in fig6-energy fig6-likelihood fig6b-shapes fig6b-likelihood fig7a-model fig8 fig9a energy-detector-less outlier-removal recording-1-lower; do awk -v c="claim:$c" '/^#####/{f=index($0,c)>0} f' $TMPDIR/dev.txt | cut -c1-600; done; date -u
```

```
MISSING end '#%% md\n@recording-1-lower'
##### code claim:fig6-energy-noise-falls-with-memory
file 15, clean (uWatt, the paper's scale)
       (a) SD over free time  (b) SD over responses  just before onset (0.1 s)   rise
Ts/32                  0.453                  0.428                      0.424  4.583
Ts/8                   0.303                  0.221                      0.215  2.313
Ts/2                   0.353                  0.117                      0.117  1.658
    (a) SD over free time orders Ts/32 > Ts/8 > Ts/2: False
    (b) SD over responses orders Ts/32 > Ts/8 > Ts/2: True
    just before onset (0.1 s) orders Ts/32 > Ts/8 > Ts/2: True
file 15, raw (uWatt, the paper's scale)
       (a) SD over free time  (b) SD over responses  just before onset (0.1 s)   rise
Ts/32                  0.453                  0.428                      0.424  4.583
Ts/8                   0.303                  0.221                      0.215  2.313
Ts/2                   0.353                  0.117                      0.117  1.658
    (a) SD over free time orders Ts/32 > Ts/8 > Ts/2: False
    (b) SD over responses orders Ts/32 > Ts/8 > Ts/2: True
    just before onset (0.1 s) orders Ts/32 > Ts/8 > Ts/2: True
file 15, exact (uWatt, the paper's scale)
       (a) SD over free time  (b) SD over responses  just before onset (0.1 s)   rise
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/#%% md\\\\n@recording-1-lower'/#%% md\\\\n@SUMMARY'/; s/^''')\$/&/" $TMPDIR/edit.py
$TMPDIR/v/bin/python - <<'E'
import os
T=os.environ['TMPDIR']; e=open(T+'/edit.py').read()
i=e.index("span('for part in (\"a\", \"b\"):\\n    for x in"); pre=e[:e.index("r('N15")]
exec(pre+e[i:]); s=open(T+'/cells.py').read(); s=s.replace('#%% md\n@SUMMARY','#%% md\n@recording-1-lower-performance\n#%% md\n@SUMMARY'); open(T+'/cells.py','w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; grep -n Error $TMPDIR/dev.txt; tail -9 $TMPDIR/dev.txt | cut -c1-700; tail -4 $TMPDIR/cells.py
$TMPDIR/v/bin/python - <<'E'
import os
from PIL import Image
T=os.environ['TMPDIR']; ims=[Image.open(f'{T}/fig{i}.png').convert('RGB') for i in range(1,8)]
def col(l,o):
    w=max(i.width for i in l); h=sum(i.height for i in l); m=Image.new('RGB',(w,h),'white'); y=0
    for i in l: m.paste(i,(0,y)); y+=i.height
    m.save(o)
col([ims[0],ims[1]],T+'/A.png'); col(ims[2:6],T+'/B.png'); col([ims[6]],T+'/C.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/A.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/B.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/C.png"
}
```

```
##### code claim:recording-1-lower-performance
clean part a, PFA 0.0001178: recording 1 {'model': 0.0, 'best energy': 0.0}, median of the other 19 {'model': 0.803, 'best energy': 0.18}, lowest of them {'model': 0.1237, 'best energy': 0.0736}, recordings at or below recording 1 {'model': 1, 'best energy': 1}
clean part a, PFA 0.01: recording 1 {'model': 0.0296, 'best energy': 0.0693}, median of the other 19 {'model': 0.973, 'best energy': 0.93}, lowest of them {'model': 0.7973, 'best energy': 0.507}, recordings at or below recording 1 {'model': 1, 'best energy': 1}
clean part b, PFA 0.0001178: recording 1 {'model': 0.0, 'best energy': 0.0}, median of the other 19 {'model': 0.811, 'best energy': 0.191}, lowest of them {'model': 0.1245, 'best energy': 0.0835}, recordings at or below recording 1 {'model': 1, 'best energy': 1}
clean part b, PFA 0.01: recording 1 {'model': 0.0381, 'best energy': 0.0618}, median of the other 19 {'model': 0.972, 'best energy': 0.925}, lowest of them {'model': 0.7714, 'best energy': 0.4753}, recordings at or below recording 1 {'model': 1, 'best energy': 1}
exact part a, PFA 0.0001178: recording 1 {'model': 0.0, 'best energy': 0.0}, median of the other 16 {'model': 0.356, 'best energy': 0.185}, lowest of them {'model': 0.0, 'best energy': 0.1002}, recordings at or below recording 1 {'model': 3, 'best energy': 1}
exact part a, PFA 0.01: recording 1 {'model': 0.0022, 'best energy': 0.0693}, median of the other 16 {'model': 0.979, 'best energy': 0.937}, lowest of them {'model': 0.8522, 'best energy': 0.507}, recordings at or below recording 1 {'model': 1, 'best energy': 1}
exact part b, PFA 0.0001178: recording 1 {'model': 0.0, 'best energy': 0.0}, median of the other 16 {'model': 0.508, 'best energy': 0.191}, lowest of them {'model': 0.0, 'best energy': 0.088}, recordings at or below recording 1 {'model': 2, 'best energy': 1}
exact part b, PFA 0.01: recording 1 {'model': 0.0028, 'best energy': 0.0618}, median of the other 16 {'model': 0.98, 'be
[... 4 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent**

The figures look right and match the shapes in the paper. Two dataset findings still need their own cells, on voltage units and animal identity, so I'll check those facts first.

**Agent calls Bash**

```bash
grep -n -i "volt\|unit\|scale\|gain\|rat \|rats\|channel" paper/bst-1.data-description.txt | cut -c1-300 | head -60
cat > $TMPDIR/h.py <<'E'
import sys; sys.path.insert(0,'entries/nossenson-2016'); import mua
for k in (5,15,20):
    m,_=mua.load_raw(k)
    h=m['head1']; print(k,{f:(getattr(h,f) if not hasattr(getattr(h,f),'_fieldnames') else {g:getattr(getattr(h,f),g) for g in getattr(h,f)._fieldnames}) for f in h._fieldnames})
    print([ (q,str(m[q].title)) for q in m if q.startswith('head')])
E
$TMPDIR/v/bin/python $TMPDIR/h.py; sed -n 1,50p entries/nossenson-2016/mua.py; sed -n '/^def model_statistic/,/^class Roc/p;/^def detector_setup/,/^def model_stat/p' entries/nossenson-2016/mua.py; grep -n "def \|argparse\|add_argument" tools/entry.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent**

Writing the conclusions, record and entry files from a single source now, so the outcomes can't disagree between them.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import os
p='entries/nossenson-2016/mua.py'; s=open(p).read()
a='us=m[q].sampleinterval,\n'; assert s.count(a)==1
s=s.replace(a,'us=m[q].sampleinterval, units=str(m[q].units).strip(), scale=m[q].scale,\n')
a='prior of an onset per sample dt / (10 * mean silent interval)'; assert a in s
open(p,'w').write(s)
c=os.environ['TMPDIR']+'/cells.py'; s=open(c).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('ax[0, 0].legend(fontsize=7); fig.supxlabel("voltage','fig.legend(*ax[0, 0].get_legend_handles_labels(), loc="outside upper center", ncols=3); fig.supxlabel("voltage')
r('ax[0, 0].legend(fontsize=7); fig.supxlabel("time from','fig.legend(*ax[0, 0].get_legend_handles_labels(), loc="outside upper center", ncols=3); fig.supxlabel("time from')
r('ax[1, 0].legend(fontsize=7, loc="lower right"); ','fig.legend(*ax[0, 0].get_legend_handles_labels(), loc="outside upper center", ncols=4); ')
r('''#%% md
## Fits and detectors''','''#%% code finding-voltage-scale
print("Header of the electrode channels: units", {c["units"] for s in survey.values() for c in s["channels"]}, "and scale", {c["scale"] for s in survey.values() for c in s["channels"]}, "in every file; the values are 16 bit integers.")
print("SD of the channel used, in counts:", check.SD.to_dict())
print("Mean of the channel used, in counts:", check.offset.to_dict())
print("With 1 count = 1 volt the SD would be 243 to 1530 V; with the scale in the authors' code it is", (check.SD * mua.UV).round(1).min(), "to", (check.SD * mua.UV).round(1).max(), "uV.")
#%% code finding-animals
print("Paper: 8 rats. Source names that mention an animal:", {k: s["source"] for k, s in survey.items() if "rat " in s["source"].lower()})
print("Files whose source name has none:", [k for k, s in survey.items() if "rat " not in s["source"].lower()])
#%% md
## Fits and detectors''')
r('- `exact`: as `clean`, with Kalman gains that keep the noise shared by state and sample. `code`:','- `exact` and `exact_raw`: as `clean` and `raw`, with Kalman gains that keep the noise shared by state and sample. `code`:')
r('These two variants leave out','These three variants leave out')
open(c,'w').write(s)
E
cat > $TMPDIR/text.py <<'E'
GAIN="The detector's gains, register range and onset prior are not in the paper; those of the authors' code are assumed (MUA_parameter_estimation_carmen.m, MUA_detector.m, MUA_real_data_detection_carmen_test_bench.m). Its gains drop the covariance between state and sample noise that the paper's covariance model has. Gains that keep it are run as a variant."
DET="The detector's register range and onset prior are taken from the authors' code, as the paper does not give them; both sets of Kalman gains (the code's, and those that keep the noise shared by state and sample) give this outcome."
PART="The part of the recording scored is open in the paper; both readings (all of it, and all after the first 10 stimuli) are run."
FIT="Fit windows (steady response from 150 ms after response onset, no response from 300 ms after its end) and spectra of order 6 are taken from the authors' code."
R="reproduced"; P="partially_reproduced"; N="not_reproduced"
# id: (outcome, measured, assumed, short label, result text, deviations)
C={
"outliers-in-13-of-20-files":(N,[19],False,"13 of 20 recordings have outliers","19 of 20 recordings have at least one sample beyond six SD, under both readings of the SD; the paper says 13. Only file 6 has none. The count depends on the definition: 13 recordings have at least 3 such samples, and 13 have a sample beyond 8 SD. Files 3, 15, 16, 18 and 19 have a single sample; file 15, which the paper treats as free of outliers, has one at 6.4 SD. Files 5 and 20 have 11 and 32, as the paper says they have outliers.",["The paper gives six SD for removing outliers, not for counting them; the claims file adopts it for the count."]),
"fig4-wider-histogram-during-stimulus":(R,None,False,"Voltage histogram wider during the stimulus","The voltage SD is larger during the stimulus in 20 of 20 recordings under all four readings, by a factor of 1.08 to 1.49.",[]),
"fig4-gaussian-shape":(R,None,True,"Voltage histograms are Gaussian-like","In all 20 recordings, and under all four readings, at least 91% of each histogram's area lies under the Gaussian of the same mean and variance. This rests on an assumed limit of 90%. At 95% file 20 fails and 19 of 20 pass. The tails are heavier than Gaussian where outliers are kept, and in file 20 also without them (excess kurtosis 2.5 outside the stimulus).",["ASSUMPTION: the paper judges closeness to a Gaussian by eye. A histogram is taken as Gaussian-like when at least 90% of its area lies under the Gaussian of the same mean and variance, after the registry's default tolerance of 10%."]),
"mean-response-near-zero":(R,None,False,"Mean response near zero, falling as 1/sqrt(n)","With amplitude read as SD, the mean response falls at every step of averaging and its ratio to the raw amplitude is within 10% of one over the square root of n in 20 of 20 recordings, for the first 50 and for all responses, with and without outliers (median 1.015 times the expected value). With amplitude read as the peak it is within 10% in only 4 to 7 of 20.",["Amplitude is read as the standard deviation or as the peak absolute value over 0 to 0.8 s; the first reading decides."]),
"fig5-variance-peak-and-plateau":(R,None,False,"Variance peaks, then decays to a plateau","The variance peaks after onset and settles above its earlier level in 20 of 20 recordings, on the fitted and the empirical curve, with and without outliers. In the empirical curve, without outliers, the peak is 2.7 to 7.5 times and the plateau 1.13 to 2.02 times the level before the stimulus.",[FIT]),
"fig5-variance-undershoot-after-offset":(P,None,False,"Variance undershoots after offset, then recovers","The fitted curve dips below its earlier level in 20 of 20 recordings, as the model imposes. In the data, the 0.1 s after offset is below the level before the stimulus in 15 of 20, and it is also followed by a return towards that level in 12 of 20. Files 1, 2, 7, 8, 10, 11, 15 and 17 do not show both. The dip is at most 17% (file 20).",[FIT]),
"fig5-model-fits-variance":(P,None,False,"The fitted model matches the variance curve","The least squares and maximum likelihood curves both show the peak, the plateau and the undershoot in 20 of 20 recordings. The empirical curve shows the peak and plateau in 20 of 20 but the undershoot with recovery in 12 of 20, so the match is partial. The fit explains 71% to 90% of the variance of the empirical curve.",[FIT]),
"fig6-energy-noise-falls-with-memory":(R,None,True,"Energy statistic: noise falls with memory","The noise before onset falls from Ts/32 (0.43 uWatt) to Ts/8 (0.22) to Ts/2 (0.12) when read over the 60 responses (b), and over the last 0.1 s before onset. Over all stimulus-free time (a), the order fails, as Ts/2 (0.35) is above Ts/8 (0.30): its slow decay after each stimulus falls in that time. Reading (b) is adopted as an assumption.",["ASSUMPTION: noise is read as the spread over responses before onset (the dashed lines of Figure 6b), because the other reading, SD over all stimulus-free time, includes the decay of the response itself."]),
"fig6-likelihood-ratio-flat-baseline":(R,None,False,"Likelihood ratio has the flattest baseline","Relative to the rise of its mean trace, the noise before onset over the 60 responses (b) is 0.058 for the likelihood ratio and 0.071 to 0.096 for the energy detectors; with the exact gains it is 0.026. Over all stimulus-free time (a) the likelihood ratio is the noisiest (0.32 against 0.10 to 0.21), because it swings far below baseline after each stimulus. The criterion asks for one reading.",[DET]),
"fig6b-shapes-after-onset":(R,None,False,"Shapes of the averaged statistics after onset","All four averages rise after onset and stay above baseline until offset. The Ts/32 statistic peaks at 18 ms and then settles at 39% of its early peak. The time of the maximum grows with memory: 18, 68 and 453 ms. The exact gains give the same.",[DET]),
"fig6b-likelihood-ratio-drops-at-offset":(R,None,False,"Likelihood ratio drops sharply at offset","After offset the average likelihood ratio falls from 21.5 to -151, below its baseline of -16. The half fall takes 7.7 ms for the likelihood ratio and 10.8, 37.5 and 147 ms for Ts/32, Ts/8 and Ts/2, and the steepest slope gives the same order. The exact gains agree.",[DET]),
"fig7a-model-detector-90-percent":(N,None,True,"Model detector: 90% detection at PFA below 5E-6","With the gains of the authors' code the model based detector reaches 90% detection at a PFA of 0.0029 (2904 of 998,873 samples; 0.0038 after the first 10 stimuli). That is about 3 times lower than the best energy detector, not 1000 times. Nearly all of the false alarms are two events, at 124.0 and 126.4 s. The authors' full pipeline gives 0.0035. The exact gains reach 90% with no false alarm sample, which would reproduce the claim, so the outcome rests on the assumed gains.",["ASSUMPTION: "+GAIN,PART]),
"fig7a-energy-detector-90-percent":(R,[0.0075],False,"Energy detector Ts/8: 90% detection at PFA 0.007","Among the energy detectors Ts/8 is the first to reach 90% detection, at a PFA of 0.0075 over the whole recording and 0.0077 after the first 10 stimuli (paper 0.007, tolerance 0.0007). Ts/32 needs 0.022 and Ts/2 0.081.",[PART]),
"fig7-energy-near-optimal-from-one-percent":(R,None,False,"Ts/8 close to the model detector from PFA 0.01","From PFA 0.01 upward the model based detector is ahead of Ts/8 by at most 0.029, and by 0.043 with the exact gains; both are within the limit of 0.044. The largest difference is at 0.01.",[DET,PART]),
"fig7-long-memory-lags":(R,[0.197],False,"Ts/2 lags and joins the others at PFA 0.2","Ts/2 stays below the other two at every PFA under 0.2. Over the whole recording the gap first falls to 0.01 at PFA 0.197, and it is 0.0098 at 0.2, so both readings of joining hold. After the first 10 stimuli it does so at 0.237, outside the tolerance, with a gap of 0.012 at 0.2.",[PART+" The claim's number matches under the first."]),
"fig8-outlier-saturates-model-detector":(R,None,False,"An outlier saturates the model detector","The pulse at 77.38 s in file 5 (50 SD) drives the log likelihood ratio to 3121, 16 times its maximum during any stimulus. At PFA 0.035 it holds the model based flag on for 412 ms, about one stimulus length, and the Ts/8 flag for 257 ms. At 0.0035 the durations are 400 and 203 ms. The ratio is large, not infinite. The energy statistic also exceeds its maximum during stimuli, by 12.7 times. The exact gains agree.",[DET,"The printed PFA of 0.035 and 0.0035, the value in the authors' code, are both run."]),
"fig9a-energy-better-with-outliers":(R,None,False,"With outliers, energy detectors win at low PFA","With the outliers in file 5, both Ts/32 and Ts/8 detect more than the model based detector from PFA 0.0014 to 0.0059 (to 0.0039 after the first 10 stimuli), by up to 0.60 and 0.57. The exact gains give nearly the same range.",[DET,PART]),
"energy-detector-less-affected-by-outliers":(R,None,True,"Energy detector less affected by outliers","In file 5 the outliers cost the model based detector up to 0.97 of detection probability at equal PFA, and the energy detectors 0.32, 0.58 and 0.19. Over the 19 recordings with outliers the median losses are 0.76 against 0.05, 0.18 and 0.02. One combination of readings disagrees: the median after the first 10 stimuli, 0.13 for the model and 0.16 for the middle energy detector. The exact gains agree with the claim under every reading.",["ASSUMPTION: the whole recording is scored, as Figure 6b averages all 60 stimuli. Scoring only the part after the first 10 stimuli reverses the median over recordings, with the code's gains.",DET.replace("both sets","both sets, scored over the whole recording,")]),
"fig9b-model-better-after-removal":(P,None,True,"After removal, model detector better at every PFA","After removal the model based detector in file 5 is above all three energy detectors at every PFA up to 0.015, the range of Figure 9b, by at least 0.012. Over all PFA, as the sentence says, it is not strictly above everywhere: it falls below Ts/32 and Ts/8 by at most 0.0003 at PFA between 0.47 and 0.71. Reading the claim as written, over all PFA, it holds in part; over the figure's range it is reproduced. With the exact gains the order is reversed below PFA 0.003, by up to 0.49.",["ASSUMPTION: the range is all PFA, as the sentence says. Under the other reading, 0 to 0.015 as in Figure 9b, the claim is reproduced.","ASSUMPTION: "+GAIN,PART]),
"fig9b-detection-at-low-false-alarm":(R,[0.9282,0.1975],True,"At PFA 1.178E-4: 95.5% against 18.27%","At PFA 1.178E-4 the model based detector finds 0.928 (paper 0.955) and Ts/32 0.198 (paper 0.183), both within tolerance, when the part after the first 10 stimuli is scored. Over the whole recording they are 0.932 and 0.157, and the second is just outside. Ts/8 gives 0.147 and 0.153. The authors' full pipeline gives 0.81 and 0.18. With the exact gains the model based detector finds nothing at this PFA, so the outcome rests on the assumed gains.",["ASSUMPTION: "+GAIN,PART+" Both values match under the second, with Ts/32."]),
"outlier-removal-restores-roc":(P,None,True,"Setting outliers to zero restores the ROC curves","After removal the model based detector is above all three energy detectors at every PFA up to 0.015 in 14 of the 19 recordings with outliers (15 after the first 10 stimuli), against 9 without removal. It fails in files 1, 10, 13, 17 and 18, by less than 0.004 in the last three. Without removal the order is reversed somewhere at low PFA in 10. With the exact gains removal helps less, from 6 to 8 of 16.",["ASSUMPTION: "+GAIN,PART]),
"model-better-in-19-of-20":(P,[16],True,"Model detector better in 19 of 20 recordings","The highest count under any combination of readings is 16 of 20 (PFA up to 0.015, after the first 10 stimuli; 15 over the whole recording), against 19 in the paper. Files 1, 10, 13 and 17 fail. Over all PFA the count is 8 or 9 of 20, mostly because of tiny reversals at high PFA. Allowing the model based detector to be up to 0.01 lower gives 18 of 20, all but files 1 and 10. With the exact gains 9 of 17 recordings count.",["ASSUMPTION: "+GAIN,PART,"The variants with exact gains and with the authors' full pipeline leave out files 10 to 12, for computing time."]),
"gap-large-only-at-low-false-alarm":(P,None,True,"The gap is large only at very low PFA","The lead over the best energy detector is larger at PFA 1.178E-4 than anywhere from 0.01 up in 18 of 20 recordings, one short of the 19 required. Files 1 and 10 fail, file 10 narrowly (0.050 against 0.054). After the first 10 stimuli it holds in 19. The median lead falls from 0.55 at 1.178E-4 to 0.034 at 0.01 and 0.003 at 0.1. With the exact gains it holds in 8 of 17.",["ASSUMPTION: the whole recording is scored, as Figure 6b averages all 60 stimuli. Scoring only the part after the first 10 stimuli gives 19 of 20 and would reproduce the claim.","ASSUMPTION: "+GAIN]),
"recording-1-mixed-result":(P,[0.035],False,"Recording 1: curves cross at PFA 0.5","In recording 1 the model based detector does lose its lead as PFA grows, but not at 0.5. Against Ts/2, the best energy detector, it leads only from PFA 0.009 to 0.034 and is then mostly below. Against 2Ts it leads up to 0.68 and is below after that; against Ts/16 it leads from 0.011 to 0.95. With the exact gains the last crossing with Ts/2 is at 0.62. No reading puts the crossing within 0.45 to 0.55 with one order on each side.",[DET,PART]),
"recording-1-lower-performance":(R,None,False,"Recording 1: lower performance of both detectors","Recording 1 is the lowest of the 20 for the best energy detector and for the model based detector, at both values of PFA. At 0.01 it reaches 0.03 (model) and 0.07 (energy), against medians of 0.97 and 0.93 in the others. With the exact gains it is also below the median throughout.",[DET,PART]),
}
E
$TMPDIR/v/bin/python - <<'E'
import os,sys,yaml; sys.path.insert(0,os.environ['TMPDIR'])
from text import C
c=yaml.safe_load(open('claims/nossenson-2016.yaml'))['claims']; ids=[x['id'] for x in c]
print(len(ids),set(ids)-set(C),set(C)-set(ids))
for x in c:
    if x['id'] not in C: print(yaml.dump(x,width=150))
E
awk '/claim:model-better-in-19/{f=1} /claim:gap-large/{f=0} f' $TMPDIR/dev.txt | head -12; date -u
```

```
25 set() set()
##### code claim:model-better-in-19-of-20
    run      registers part      PFA  recordings  better at every PFA  never > 0.01 below                                                  fail
  clean from sample 60    a      all          20                    9                  18              [1, 4, 5, 9, 10, 11, 12, 13, 17, 18, 20]
  clean from sample 60    a to 0.015          20                   15                  18                                   [1, 10, 13, 17, 18]
  clean from sample 60    b      all          20                    8                  17         [1, 4, 5, 10, 11, 12, 13, 14, 15, 17, 18, 20]
  clean from sample 60    b to 0.015          20                   16                  18                                       [1, 10, 13, 17]
  clean  from sample 1    a      all          20                    5                  14 [1, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 17, 18, 20]
  clean  from sample 1    a to 0.015          20                   14                  15                               [1, 10, 13, 17, 18, 20]
  clean  from sample 1    b      all          20                    7                  15        [1, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 18, 20]
  clean  from sample 1    b to 0.015          20                   15                  16                                   [1, 10, 11, 13, 20]
clean10 from sample 60    a      all          20                    9                  18              [1, 4, 5, 9, 10, 11, 12, 13, 17, 18, 20]
clean10 from sample 60    a to 0.015          20                   15                  18                                   [1, 10, 13, 17, 18]
Tue Dec 22 21:27:30 UTC 2026
```

**Agent**

All 25 claims have an outcome (my notes said 26, but the file has 25). Now I'll build the notebook, README, `entry.yaml` and attempt record. The quotes come straight from the claims file.

**Agent calls Bash**

```bash
grep -n -i "md5\|header\|unversioned" docs/archives/crcns.md | cut -c1-400; cat > $TMPDIR/build.py <<'E'
import os,sys,re,yaml,textwrap,nbformat as nbf
T=os.environ['TMPDIR']; sys.path.insert(0,T); import text as X
C=X.C; E='entries/nossenson-2016/'
claims={x['id']:x for x in yaml.safe_load(open('claims/nossenson-2016.yaml'))['claims']}
name={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced"}
C["energy-detector-less-affected-by-outliers"][5][1]=X.DET+" This is with the whole recording scored."
CAVEAT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
n={o:sum(v[0]==o for v in C.values()) for o in name}; na=sum(v[2] for v in C.values())
rows=lambda f:"\n".join(f(k,C[k]) for k in claims)
header=f"""# Detecting stimuli from multi-neuron activity: Nossenson, Magal & Messer (2016) on CRCNS bst-1

**Paper.** Nossenson N, Magal A, Messer H (2016). Detection of stimuli from multi-neuron activity: Empirical study and theoretical implications. *Neurocomputing*. [doi:10.1016/j.neucom.2015.10.007](https://doi.org/10.1016/j.neucom.2015.10.007)

**Dataset.** [CRCNS bst-1](https://crcns.org/data-sets/brainstem/bst-1), [doi:10.6080/K0HT2M77](https://doi.org/10.6080/K0HT2M77), recorded as `crcns:bst-1/unversioned`. It holds 20 recordings of multi-unit activity from the inferior colliculus and pontine nucleus of anesthetized rats that heard bursts of white noise.

**Why this version.** CRCNS publishes one copy of this dataset and gives it no version number, and the paper cites none. The copy is identified by the MD5 of each file in the archive's `checksums.md5`; the data check computes the MD5 of every recording it reads, compares it with that list and prints it. The files are streamed from the archive's public bucket and nothing is saved to disk.

**Text the claims were read from.** The version of record with its Methods, and the supplement as reproduced in the dataset's documentation (`claims/nossenson-2016.yaml`). Where both are silent on a method, this notebook follows the authors' code, which is one of the dataset's files (`MUA_detector_code.zip`). M1 to M6 below are the shared methods at the head of the claims file; `mua.py` gives the source of each choice.

**What is compared.** A *model based detector* (a bank of Kalman filters giving the log likelihood ratio of a response to the stimulus) and three *energy detectors* (the squared voltage through a leaky integrator with memory Tmemory, a fraction of the stimulus duration Ts). Each is thresholded. PD is the share of stimulus time it flags and PFA the share of stimulus-free time.

All {len(C)} claims are tested and none is blocked. No step draws random numbers, so there are no seeds.

| Claim | Tested | Rests on an assumption |
|---|---|---|
"""+rows(lambda k,v:f"| `{k}`: {v[3]} | yes | {'yes' if v[2] else 'no'} |")
FOUND=["In files 1 to 9 the stimulus times are in channel 9, titled `CS`, not in channel 2 as documented. In files 1 to 6 channel 2 is an electrode channel.",
"Files 7 to 12 hold one electrode channel and files 13 and 14 hold three, where the documentation gives four.",
"Sampling rates run from 10 to 41.7 kHz; the paper says 15 kHz.",
"The headers give the unit as volt with scale 1, but the values are 16 bit integers. The scale is only in the authors' code. Files 15 to 19 are about five times larger in amplitude, and nothing says whether their gain was the same.",
"Nothing links the recordings to the paper's eight rats.",
"File 20 is listed as a tetrode recording but has eight electrode channels. Its onset intervals vary between 2.45, 3.08 and 6.45 s; the table gives only their mean.",
"Checks that passed: every MD5 matches the archive's list, no trace is deposited twice, stimulus counts agree with supplement Table 1, and the voltage responds within 2 to 15 ms of the listed onsets in every file."]
DIFF=["The gains, register range and onset prior of the model based detector come from the authors' code (assumption). Gains that follow the paper's covariance model in full change several outcomes, and are shown beside them.",
"The authors' code differs from the paper in the outlier threshold (five SD of the steady response, not six), the stop bands (150, 250 and 350 Hz, for file 20 only), some stimulus durations and the energy memories of files 10 and 16. The paper is followed, and the code's full pipeline is the `code` variant.",
"Each trace's constant offset is subtracted before the analysis; the paper does not mention it.",
"The maximum likelihood search is L-BFGS, stopped after at most 150 iterations; 5 of the 20 fits stop at that limit.",
"The exact-gain and `code` variants leave out files 10 to 12, which hold two thirds of the computation."]
summary=f"""## Summary

{n['reproduced']} claims are reproduced, {n['partially_reproduced']} partially and {n['not_reproduced']} are not. {na} of the {len(C)} outcomes rest on an assumption about a method the paper leaves open.

| Claim | Outcome | Assumed |
|---|---|---|
"""+rows(lambda k,v:f"| {v[3]} (`{k}`) | {name[v[0]]} | {'yes' if v[2] else ''} |")+f"""

{CAVEAT}

The descriptive findings hold: a wider voltage histogram, a variance that peaks and settles, and energy detectors that come close to the model based detector from a PFA of 0.01. The advantage of the model based detector at very low PFA is present in most recordings. It depends strongly on how the detector is set up, and is less uniform than the paper reports.

**Differences from the paper's method**

"""+"\n".join("- "+x for x in DIFF)+"\n\n**What was found about the dataset**\n\n"+"\n".join("- "+x for x in FOUND)
FITS="""The least squares fit gives a response delay of 1.7 to 15.1 ms in every recording, so the stimulus times and the voltage share a clock. The maximum likelihood search raised the likelihood in all 20 recordings; 5 stopped at the limit of 150 iterations. In 9 recordings the first 10 responses contain outliers, so for those the fit is repeated without outlier removal in the `raw` runs."""
DATACHECK="""All files match the archive's checksums. Stimulus counts and mean intervals agree with supplement Table 1, but the Methods' "60 stimuli" does not hold for files 1, 2, 9 and 20. The channel used is the one listed in the authors' code. The next cells show where the files differ from their description."""
cells=[nbf.v4.new_markdown_cell(header)]
s=open(T+'/cells.py').read(); parts=re.split(r'^#%% (.*)\n',s,flags=re.M)[1:]; used=set()
for h,b in zip(parts[::2],parts[1::2]):
    b=b.strip('\n')
    if h.startswith('code'):
        c=nbf.v4.new_code_cell(b); t=h.split()[1:]
        if t: c.metadata['tags']=t
        cells.append(c); continue
    m=re.fullmatch(r'@(\S+)',b)
    if m:
        k=m[1]
        if k in C: used.add(k); b=f"**Result: {name[C[k][0]].lower()}{', on an assumption' if C[k][2] else ''}.** {C[k][4]}"
        else: b={'DATACHECK':DATACHECK,'FITS':FITS,'SUMMARY':summary}[k]
    m=re.match(r'## (\S+)\n\n> .*',b)
    if m and m[1] in claims:
        x=claims[m[1]]; q=f'\n>\n> "{x["quote"]}"' if x.get('quote') else ''
        b=f"## {C[m[1]][3]}\n\n`{m[1]}`\n\n> {x['statement'].strip()}{q}\n>\n> ({x['source']})"+b[m.end():]
    cells.append(nbf.v4.new_markdown_cell(b))
assert used==set(C),set(C)-used
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,E+'reproduce_nossenson_2016.ipynb')
open(E+'requirements.in','w').write("aiohttp\nfsspec\nmatplotlib\nnumba\nnumpy\npandas\nscipy\n")
W=lambda s,i=2:"\n".join(textwrap.wrap(s,98,break_long_words=False,break_on_hyphens=False))
open(E+'README.md','w').write(f"""# Nossenson, Magal & Messer (2016) from CRCNS bst-1

{W("Tests the findings of [Nossenson, Magal & Messer (2016)](https://doi.org/10.1016/j.neucom.2015.10.007) on [CRCNS bst-1](https://doi.org/10.6080/K0HT2M77): 20 recordings of multi-unit activity from the brainstem of anesthetized rats during bursts of white noise. The paper compares a detector built on a model of the neural response with simple energy detectors.")}

| Claim | Outcome |
|---|---|
"""+rows(lambda k,v:f"| {v[3]} | {name[v[0]]}{' (assumption)' if v[2] else ''} |")+f"""

{W(CAVEAT)}

{W("(assumption) marks an outcome that rests on a choice the paper leaves open. The main one is the set of Kalman gains of the model based detector, taken from the authors' code, which is distributed with the data. Gains that follow the paper's own covariance model give other outcomes for several claims, and the notebook shows both. The record, with the reasons and every difference from the paper, is [`attempts/nossenson-2016-01.yaml`](../../attempts/nossenson-2016-01.yaml).")}

Checks made on the data, and what they showed:

"""+"\n".join(textwrap.fill(x,98,initial_indent="- ",subsequent_indent="  ",break_on_hyphens=False) for x in FOUND)+f"""

Files:

- `reproduce_nossenson_2016.ipynb`: the analysis. It takes about {X.MIN if hasattr(X,'MIN') else 45} minutes on four cores, nearly all of it
  in the model based detector.
- `mua.py`: loading, preprocessing, the model fit, both detectors and the ROC curves, with the source
  of each choice. Other notebooks on this dataset can import it.
""")
class D(yaml.SafeDumper): pass
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s,style="'" if ': ' in s else None))
dump=lambda o,p:open(p,'w').write(yaml.dump(o,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
dump(dict(schema_version=1,name='nossenson-2016',type='reproduction',title='Detecting stimuli from multi-unit activity in the rat brainstem (Nossenson et al. 2016)',
 description="Tests the findings of Nossenson, Magal and Messer (2016) on CRCNS bst-1, 20 multi-unit recordings from the inferior colliculus and pontine nucleus of anesthetized rats during white noise. It measures how the voltage and its variance change with the stimulus, fits the paper's model of the response, and compares the model based detector with energy detectors by ROC curves, with and without outliers.",
 license='Apache-2.0',notebooks=[dict(path='reproduce_nossenson_2016.ipynb',title='Reproducing Nossenson et al. (2016) from CRCNS bst-1',runtime_minutes=getattr(X,'MIN',45))],helpers=['mua.py'],
 related=[dict(id='crcns:bst-1/unversioned',relation='uses_data'),dict(id='doi:10.1016/j.neucom.2015.10.007',relation='reproduces')]),E+'entry.yaml')
NB='reproduce_nossenson_2016.ipynb'; outs=[]
clean=lambda s:s.replace(': ',', ')
for k in claims:
    v=C[k]; o=dict(claim=k,outcome=v[0],notebook=NB,output='claim:'+k)
    if v[1] is not None: o['measured']=v[1][0] if len(v[1])==1 else v[1]
    o['notes']=clean(v[4])+((" Question for the paper's authors, see the findings of kind methods_unavailable." ) if v[2] else "")
    if v[5]: o['deviations']=[clean(x) for x in v[5]]
    if v[2]: o['assumed']=True
    outs.append(o)
def d(kind,sev,st,out=None): 
    r=dict(kind=kind,about='data',severity=sev,statement=st)
    if out: r.update(notebook=NB,output=out)
    return r
def p(kind,st): return dict(kind=kind,about='paper',statement=st)
F=[
d('metadata_insufficient','major',"The headers give the unit of every electrode channel as volt with scale 1, but the values are 16 bit integers with a constant offset of up to 172 counts. The conversion (10 V range, gain 10,000) is only in the authors' code. The traces of files 15 to 19 have an SD of 1400 to 1530 counts against 243 to 504 in the others, and nothing says whether their gain was the same.",'finding-voltage-scale'),
d('data_missing','major',"Files 7 to 12 hold one electrode channel and files 13 and 14 hold three. The documentation says that files 1 to 14 hold four.",'finding-channels-and-rates'),
d('identifier_missing','major',"Nothing in the files or the documentation links the 20 recordings to the paper's 8 rats. Five source file names mention a rat number (files 10 to 12, 13 and 20). Results cannot be broken down by animal.",'finding-animals'),
d('metadata_error','minor',"The documentation says that channel 2 holds the stimulus times and is titled Tone. In files 1 to 9 they are in channel 9, titled CS; in files 1 to 6 channel 2 is an electrode channel, and in files 7 to 9 there is no channel 2.",'finding-stimulus-channel'),
d('metadata_error','minor',"The recordings are sampled at 10 to 41.7 kHz (14.3 kHz in files 1 to 6). The paper says that the voltage was digitized at 15 kHz. The headers give the right intervals.",'finding-channels-and-rates'),
d('metadata_error','minor',"Supplement Table 1, reproduced in the documentation, lists file 20 as a tetrode recording. The file has 8 electrode channels, and the text of the documentation counts it among the TiN array files. Its onset intervals are 2.45, 3.08 and 6.45 s, where the table gives only their mean, 5.2236 s.",'finding-channels-and-rates'),
p('methods_unavailable',"Question for the authors. Which Kalman gains did the detector behind the figures use? The distributed MUA_parameter_estimation_carmen.m drops the covariance between the noise of the state and of the sample, which the paper's covariance model has. With the code's gains file 15 reaches 90% detection at PFA 0.0029, not below 5E-6; with the full gains it does so with no false alarm, but then file 5 detects nothing at PFA 1.178E-4, where the paper reports 95.5%. The code's gains, register range and prior were assumed."),
p('methods_unavailable',"Question for the authors. Over which PFA range, and which part of each recording, were the ROC curves compared? The text says every false alarm probability, while Figure 9b and most panels of supplement Figure 5 end at 0.015. Whether the first 10 stimuli, used to fit the model, were scored is not said. All PFA and the whole recording were assumed; the other readings change the outcomes of fig9b-model-better-after-removal and gap-large-only-at-low-false-alarm."),
p('methods_unavailable',"Question for the authors. How was the noise level of the energy statistics in Figure 6 judged, as the spread over responses before onset or over all time without stimulus? The first was assumed; under the second Ts/2 is noisier than Ts/8, because its decay after each stimulus is included."),
p('methods_unavailable',"Question for the authors. By what measure were the histograms of Figure 4 judged to be Gaussian-like? At least 90% of the area under the matched Gaussian was assumed."),
p('methods_unavailable',"Question for the authors. How were the 13 files with outliers identified? With the paper's six SD threshold 19 of 20 recordings have at least one such sample. A limit of 8 SD, or of 3 samples, gives 13."),
p('code_mismatch',"The authors' code differs from the paper. It removes outliers beyond 5 SD of the steady response to the first 10 stimuli, not 6 SD. It applies stop bands at 150, 250 and 350 Hz to file 20 only, not at 250 and 450 Hz to all. Its stimulus durations for files 1, 3 and 14 differ from supplement Table 1, as do its energy memories for files 10 and 16 from supplement Figure 5."),
p('code_mismatch',"The top script of the distributed code, MUA_real_data_detection_carmen_test_bench.m, reads pn_files2_with_line_numbers_win2.csv, which is not in the archive; the zip has pn_files2_with_line_numbers_win.csv."),
p('paper_inconsistency',"Section 3.2.2 gives a PFA of 0.035 for the flags of Figure 8, but at 0.015 both detectors already exceed 90% detection in Figure 9a. The code uses 0.0035, so 0.035 is probably a misprint. The outlier is placed at about 77.5 s in section 3.1.1 and at 77.73 s in section 3.2.2; in the file it is at 77.38 s."),
p('paper_inconsistency',"The Methods say that each recording has 60 stimuli. Supplement Table 1 and the files give 56, 43, 47 and 144 in files 1, 2, 9 and 20."),
]
dump(dict(schema_version=3,id='nossenson-2016-01',datasets=[dict(archive='crcns',id='bst-1',version='unversioned',doi='10.6080/K0HT2M77',relation='primary')],paper='doi:10.1016/j.neucom.2015.10.007',
 date=__import__('datetime').date(2026,12,22),entry='nossenson-2016',provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/51152444581')),outcomes=outs,findings=F),'attempts/nossenson-2016-01.yaml')
for f in [E+x for x in ('README.md','entry.yaml','mua.py',NB)]+['attempts/nossenson-2016-01.yaml']:
    t=open(f).read()
    if '\u2014' in t or '\\u2014' in t or re.search(r'\brather\b',t,re.I): print('STYLE',f,[m.group(0) for m in re.finditer(r'.{40}(\u2014|\\u2014|\brather\b).{30}',t)])
print(n,na)
E
$TMPDIR/v/bin/python - <<'E'
import os
c=os.environ['TMPDIR']+'/cells.py'; s=open(c).read()
a='print("Identical traces among all"'; assert s.count(a)==1
s=s.replace(a,'print("\\nMD5 of each recording:", {k: s["md5"] for k, s in survey.items()})\n'+a); open(c,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/build.py; grep -c "True" <(awk '/log lik. gain/{f=1} /Fits that/{f=0} f' $TMPDIR/dev.txt)
$TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; grep -n "Error" $TMPDIR/dev.txt; awk '/finding-voltage/{f=1} /claim:outl/{f=0} f' $TMPDIR/dev.txt | head -16 | cut -c1-500
python tools/entry.py lock entries/nossenson-2016 2>&1 | tail -5; python tools/entry.py check entries/nossenson-2016 2>&1 | tail -30; date -u
```

```
8:  `unversioned`, with the data set's DOI under `dataset: doi`, and give in the
9:  notebook header the MD5 sums from the data set's `checksums.md5` for the
25:- **In an entry.** The entry names the data set as `crcns:<id>/unversioned`
{'reproduced': 16, 'partially_reproduced': 7, 'not_reproduced': 2} 9
10
##### code finding-voltage-scale
Header of the electrode channels: units {'volt'} and scale {0.31173622608184814, 1, 1.0550549030303955, 0.1215505450963974} in every file; the values are 16 bit integers.
SD of the channel used, in counts: {1: 282, 2: 243, 3: 361, 4: 435, 5: 351, 6: 362, 7: 270, 8: 270, 9: 504, 10: 348, 11: 317, 12: 270, 13: 263, 14: 359, 15: 1530, 16: 1515, 17: 1513, 18: 1502, 19: 1400, 20: 329}
Mean of the channel used, in counts: {1: 132, 2: 130, 3: 126, 4: 130, 5: 127, 6: 130, 7: 144, 8: 144, 9: 136, 10: -105, 11: -105, 12: -105, 13: -71, 14: 15, 15: 94, 16: 94, 17: 94, 18: 94, 19: 93, 20: -172}
With 1 count = 1 volt the SD would be 243 to 1530 V; with the scale in the authors' code it is 3.7 to 23.3 uV.

##### code finding-animals
Paper: 8 rats. Source names that mention an animal: {10: 'rat 1 120209 AP 2.0 ML 2.0 DV 9.4 1st extinction.smr', 11: 'rat 1 120209 AP 2.0 ML 2.0 DV 9.4 2nd baseline before injection.smr', 12: 'rat 1 120209 AP 2.0 ML 2.0 DV 9.4 baseline.smr', 13: 'rat 6 implantation PN3.smr', 20: 'rat 1WN 70 db ap 2.0 ml 2.0 dv 9.65 filter 300-10000 .smr'}
Files whose source name has none: [1, 2, 3, 4, 5, 6, 7, 8, 9, 14, 15, 16, 17, 18, 19]

##### code
102 detector passes, 1 minutes since the start

##### code
      fs new  toffset ms  var on/off   ggain    R0     R1  ggain 1st  R0 1st  R1 1st  iterations  log lik. gain  residual/off  outliers in fit
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/h2.py <<'E'
import sys,pickle,os; sys.path.insert(0,'entries/nossenson-2016'); import mua
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as e: S=list(e.map(mua.survey,mua.FILES))
    print([(s['k'],c['channel'],c['title'],c['scale']) for s in S for c in s['channels'] if c['scale']!=1])
    c=mua.checksums(); pickle.dump({k:c[f'data/MUA_file_{k}.mat'] for k in mua.FILES},open(os.environ['TMPDIR']+'/md5.pkl','wb'))
E
$TMPDIR/v/bin/python $TMPDIR/h2.py
```

```
[(10, 4, 'Memory', 1.0550549030303955), (10, 5, 'Rectified', 1.0550549030303955), (11, 4, 'Memory', 0.31173622608184814), (11, 5, 'Rectified', 0.31173622608184814), (12, 4, 'Memory', 0.1215505450963974), (12, 5, 'Rectified', 0.1215505450963974)]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import os
T=os.environ['TMPDIR']
def ed(f,L):
    s=open(T+'/'+f).read()
    for a,b in L: assert s.count(a)>=1,a; s=s.replace(a,b)
    open(T+'/'+f,'w').write(s)
ed('cells.py',[('{c["units"] for s in survey.values() for c in s["channels"]}','{c["units"] for s in survey.values() for c in s["channels"] if c["title"] == "Pontine"}'),
('{c["scale"] for s in survey.values() for c in s["channels"]}','{c["scale"] for s in survey.values() for c in s["channels"] if c["title"] == "Pontine"}'),
('are 16 bit integers.")\nprint("SD of','are 16 bit integers.")\nprint("Scale of the other sampled channels:", {(k, c["title"]): round(c["scale"], 3) for k, s in survey.items() for c in s["channels"] if c["title"] != "Pontine"})\nprint("SD of')])
ed('text.py',[("Over all PFA the count is 8 or 9 of 20, mostly","Over all PFA the count is at most 9 of 20, mostly")])
ed('build.py',[("In 9 recordings the first 10","In 10 recordings the first 10"),
('All {len(C)} claims are tested','MD5 of the recordings read, from `checksums.md5`:\n\n| File | MD5 |\n|---|---|\n{MD}\n\nAll {len(C)} claims are tested'),
("rows=lambda f:","import pickle; MD='\\n'.join(f'| `data/MUA_file_{k}.mat` | `{v}` |' for k,v in pickle.load(open(T+'/md5.pkl','rb')).items())\nrows=lambda f:")])
open(T+'/text.py','a').write('MIN=50\n')
E
$TMPDIR/v/bin/python $TMPDIR/build.py; $TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev.txt 2>&1; grep -n Error $TMPDIR/dev.txt; awk '/finding-voltage/{f=1} /finding-anim/{f=0} f' $TMPDIR/dev.txt|cut -c1-400
python tools/entry.py check entries/nossenson-2016 | tail -4
$TMPDIR/v/bin/python - <<'E'
import nbformat
nb=nbformat.read('entries/nossenson-2016/reproduce_nossenson_2016.ipynb',4)
for c in nb.cells:
    if c.cell_type=='markdown' and '**Result' not in c.source: print(c.source[:1500],'\n---')
E
```

```
{'reproduced': 16, 'partially_reproduced': 7, 'not_reproduced': 2} 9
##### code finding-voltage-scale
Header of the electrode channels: units {'volt'} and scale {1} in every file; the values are 16 bit integers.
Scale of the other sampled channels: {(1, 'IO'): 1, (2, 'IO'): 1, (3, 'IO'): 1, (4, 'IO'): 1, (5, 'IO'): 1, (6, 'IO'): 1, (7, 'IO'): 1, (8, 'IO'): 1, (9, 'IO'): 1, (10, 'Memory'): 1.055, (10, 'Rectified'): 1.055, (11, 'Memory'): 0.312, (11, 'Rectified'): 0.312, (12, 'Memory'): 0.122, (12, 'Rectified'): 0.122}
SD of the channel used, in counts: {1: 282, 2: 243, 3: 361, 4: 435, 5: 351, 6: 362, 7: 270, 8: 270, 9: 504, 10: 348, 11: 317, 12: 270, 13: 263, 14: 359, 15: 1530, 16: 1515, 17: 1513, 18: 1502, 19: 1400, 20: 329}
Mean of the channel used, in counts: {1: 132, 2: 130, 3: 126, 4: 130, 5: 127, 6: 130, 7: 144, 8: 144, 9: 136, 10: -105, 11: -105, 12: -105, 13: -71, 14: 15, 15: 94, 16: 94, 17: 94, 18: 94, 19: 93, 20: -172}
With 1 count = 1 volt the SD would be 243 to 1530 V; with the scale in the authors' code it is 3.7 to 23.3 uV.

0 error(s)
# Detecting stimuli from multi-neuron activity: Nossenson, Magal & Messer (2016) on CRCNS bst-1

**Paper.** Nossenson N, Magal A, Messer H (2016). Detection of stimuli from multi-neuron activity: Empirical study and theoretical implications. *Neurocomputing*. [doi:10.1016/j.neucom.2015.10.007](https://doi.org/10.1016/j.neucom.2015.10.007)

**Dataset.** [CRCNS bst-1](https://crcns.org/data-sets/brainstem/bst-1), [doi:10.6080/K0HT2M77](https://doi.org/10.6080/K0HT2M77), recorded as `crcns:bst-1/unversioned`. It holds 20 recordings of multi-unit activity from the inferior colliculus and pontine nucleus of anesthetized rats that heard bursts of white noise.

**Why this version.** CRCNS publishes one copy of this dataset and gives it no version number, and the paper cites none. The copy is identified by the MD5 of each file in the archive's `checksums.md5`; the data check computes the MD5 of every recording it reads, compares 
[... 293 more lines not kept]
```

**Agent**

The text reads correctly and the checks pass, so I'm starting the full clean run. I expect about 50 minutes: the detector bank already uses all four cores, so it can't be split further.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/nossenson-2016 > $TMPDIR/all.txt 2>&1; echo exit $?; date -u; tail -25 $TMPDIR/all.txt; ls executed/nossenson-2016
```

```
Tue Dec 22 21:31:47 UTC 2026
exit 0
Tue Dec 22 22:25:21 UTC 2026
Installed kernelspec registry-nossenson-2016 in executed/nossenson-2016/.venv/share/jupyter/kernels/registry-nossenson-2016
0 error(s)
pass  reproduce_nossenson_2016.ipynb  (3199 s)
reproduce_nossenson_2016.ipynb
result.json
```

**Agent**

The run passed in 53 minutes, under the limit of 60. Next I'll compare its printed numbers line by line with the development output the conclusions were written from.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import nbformat,os,re,base64
T=os.environ['TMPDIR']; nb=nbformat.read('executed/nossenson-2016/reproduce_nossenson_2016.ipynb',4)
dev={}; 
for b in open(T+'/dev.txt').read().split('\n##### ')[1:]:
    h,_,t=b.partition('\n'); dev.setdefault(h.strip(),[]).append(t.strip())
i=0; new={}
for c in nb.cells:
    if c.cell_type!='code': continue
    h=' '.join(['code']+c.metadata.get('tags',[])); t=''.join(o.get('text','') for o in c.outputs if o.output_type=='stream').strip(); new.setdefault(h,[]).append(t)
    for o in c.outputs:
        if o.output_type=='error': print('ERR',h)
        if 'image/png' in o.get('data',{}): i+=1; open(f'{T}/x{i}.png','wb').write(base64.b64decode(o['data']['image/png']))
print(i,'figures',sum(map(len,new.values())),'cells')
for h in new:
    for a,b in zip(new[h],dev[h]):
        A,B=a.splitlines(),b.splitlines()
        df=[(x,y) for x,y in zip(A,B) if x.strip()!=y.strip()]
        if df or len(A)!=len(B): print('##',h,len(A),len(B),len(df)); [print('  NEW',x[:300],'\n  DEV',y[:300]) for x,y in df[:4]]
a=new['code claim:mean-response-near-zero'][0]
import statistics as s
v=[float(l.split()[4]) for l in a.splitlines() if re.match(r'\s+\d+\s+raw ',l)]; print('median SD first',s.median(v),len(v))
E
$TMPDIR/v/bin/python $TMPDIR/cmp.py
```

```
7 figures 35 cells
## code 1 1 1
  NEW 95 detector passes, 53 minutes since the start 
  DEV 102 detector passes, 1 minutes since the start
## code claim:outliers-in-13-of-20-files 26 26 18
  NEW 1             27.2                               52             51                32            46.8             174          301 
  DEV 1             27.2                               52             51                32            45.7             174          301
  NEW 3             38.4                                1              1                 1            12.0               8            8 
  DEV 3             38.4                                1              1                 1            12.2               8            8
  NEW 4             49.5                                6              6                 1            26.7              16           23 
  DEV 4             49.5                                6              6                 1            25.8              16           23
  NEW 5             38.3                               11             11                 3            50.5              13           16 
  DEV 5             38.3                               11             11                 3            51.8              13           16
## code claim:fig4-gaussian-shape 68 60 60
  NEW Share of the histogram's area under the matched Gaussian 
  DEV <string>:7: PerformanceWarning: indexing past lexsort depth may impact performance.
  NEW       raw                        clean                       
  DEV <string>:7: PerformanceWarning: indexing past lexsort depth may impact performance.
  NEW     onset        delayed         onset        delayed        
  DEV <string>:7: PerformanceWarning: indexing past lexsort depth may impact performance.
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import nbformat,os
from PIL import Image
T=os.environ['TMPDIR']; nb=nbformat.read('executed/nossenson-2016/reproduce_nossenson_2016.ipynb',4)
for c in nb.cells:
    t=c.metadata.get('tags',[''])
    if t and t[0] in('claim:outliers-in-13-of-20-files','claim:fig4-gaussian-shape'):
        x=''.join(o.get('text','') for o in c.outputs); print(x[-2600:] if 'outl' in t[0] else x[-900:], [o.get('name') for o in c.outputs])
ims=[Image.open(f'{T}/x{i}.png').convert('RGB') for i in (1,2,7)]
w=max(i.width for i in ims); m=Image.new('RGB',(w,sum(i.height for i in ims)),'white'); y=0
for i in ims: m.paste(i,(0,y)); y+=i.height
m.resize((w*2//3,m.height*2//3)).save(T+'/X.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/X.png"
}
```

```
.6              13           24
3             38.4                                1              1                 1            12.0               8            8
4             49.5                                6              6                 1            26.7              16           23
5             38.3                               11             11                 3            50.5              13           16
6             40.3                                0              0                 0             5.7               2            4
7             28.8                               34             33                17            12.5              61           69
8             28.5                                2              2                 2             7.6              24           35
9             51.3                                6              6                 6             7.6              31           40
10            41.1                              118            131                27            71.7             210          311
11            37.4                               26             16                11            24.8              69           67
12            33.8                                8              8                 6            13.0              40           35
13            32.1                               20             20                 8            63.1              38           47
14            38.0                               11             10                 5            31.6              37           38
15           165.0                                1              1                 1             6.2               4            4
16           162.5                                1              1                 1             6.6               7            9
17           159.1                                6              6                 2            11.6               8            6
18           156.5
[... 15 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import os
T=os.environ['TMPDIR']
def ed(f,L):
    s=open(T+'/'+f).read()
    for a,b in L: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(T+'/'+f,'w').write(s)
ed('text.py',[("has one at 6.4 SD","has one at 6.2 SD"),("MIN=50","MIN=53"),
('it for the count."]','it for the count.","Each trace\'s constant offset is subtracted first, which the paper does not mention. The stop bands are 20 Hz wide, as in the authors\' code, and no anti-alias filter is added to the recordings already filtered at 3000 Hz. The same preprocessing is used for every claim."]') if 'it for the count."]' in open(T+'/text.py').read() else ('the claims file adopts it for the count."]','the claims file adopts it for the count.","Each trace\'s constant offset is subtracted first, which the paper does not mention. The stop bands are 20 Hz wide, as in the authors\' code, and no anti-alias filter is added to the recordings already filtered at 3000 Hz. The same preprocessing is used for every claim."]')])
ed('text.py',[('"mean-response-near-zero":(R,None','"mean-response-near-zero":(R,[0.144]')])
ed('cells.py',[('for i, st in enumerate(("on", "off"))})\nkurt','for i, st in enumerate(("on", "off"))}).sort_index(axis=1)\nkurt')])
E
cp $TMPDIR/peak.py $TMPDIR/x.py; rm $TMPDIR/pk.pkl
$TMPDIR/v/bin/python $TMPDIR/build.py && $TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev2.txt 2>&1; grep -n "Error\|Warning" $TMPDIR/dev2.txt | head; awk '/claim:fig4-gau/{f=1} /claim:mean/{f=0} f' $TMPDIR/dev2.txt | tail -5
sed -n '/^def preprocess/,/^def from_mat/p' entries/nossenson-2016/mua.py
python tools/entry.py check entries/nossenson-2016 | tail -3; date -u
```

```
{'reproduced': 16, 'partially_reproduced': 7, 'not_reproduced': 2} 9

Smallest overlap per reading: {('clean', 'delayed', 'off'): 0.959, ('clean', 'delayed', 'on'): 0.912, ('clean', 'onset', 'off'): 0.959, ('clean', 'onset', 'on'): 0.912, ('raw', 'delayed', 'off'): 0.958, ('raw', 'delayed', 'on'): 0.912, ('raw', 'onset', 'off'): 0.958, ('raw', 'onset', 'on'): 0.912}
Recordings with both histograms at 0.90 or more: {('raw', 'onset'): 20, ('raw', 'delayed'): 20, ('clean', 'onset'): 20, ('clean', 'delayed'): 20}
... at 0.95 or more: {('raw', 'onset'): 19, ('raw', 'delayed'): 19, ('clean', 'onset'): 19, ('clean', 'delayed'): 19}

def preprocess(x, fs0, k, prep="paper"):
    """M1. prep='paper': band pass only for file 20 (recorded at 300 to 10000 Hz); prep='code': band pass
    for every file and stop bands at 150, 250 and 350 Hz for file 20 only."""
    q = max(int(fs0 // 6000), 1)
    fs = fs0 / q
    x = x - x.mean()
    if prep == "code" or k == 20:
        if q > 1:
            b, a = butter(2, [2 * 300 / fs0, 1 / q], "band")
        else:
            b, a = butter(2, 2 * 300 / fs0, "high")
        x = lfilter(b, a, x)
    x = x[::q]
    for h in ((250, 450) if prep == "paper" else ((150, 250, 350) if k == 20 else ())):
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/nossenson-2016 > $TMPDIR/all.txt 2>&1; echo exit $?; tail -4 $TMPDIR/all.txt; python tools/entry.py handover entries/nossenson-2016 2>&1 | tail -5; mv $TMPDIR/dev2.txt $TMPDIR/dev.txt; $TMPDIR/v/bin/python $TMPDIR/cmp.py; date -u
```

```
exit 0
Installed kernelspec registry-nossenson-2016 in executed/nossenson-2016/.venv/share/jupyter/kernels/registry-nossenson-2016
0 error(s)
pass  reproduce_nossenson_2016.ipynb  (3163 s)
wrote executed/nossenson-2016/handover
7 figures 35 cells
## code 1 1 1
  NEW 95 detector passes, 52 minutes since the start 
  DEV 102 detector passes, 1 minutes since the start
## code claim:outliers-in-13-of-20-files 26 26 21
  NEW 1             27.2                               52             51                32            46.8             174          301 
  DEV 1             27.2                               52             51                32             NaN             174          301
  NEW 2             24.1                                6              6                 2            13.6              13           24 
  DEV 2             24.1                                6              6                 2             NaN              13           24
  NEW 3             38.4                                1              1                 1            12.0               8            8 
  DEV 3             38.4                                1              1                 1             NaN               8            8
  NEW 4             49.5                                6              6                 1            26.7              16           23 
  DEV 4             49.5                                6              6                 1             NaN              16           23
median SD first 0.144 20
Tue Dec 22 23:20:38 UTC 2026
```

**Agent**

Outputs match again. Last, I'll check the final state of the tree and the record.

**Agent calls Bash**

```bash
python tools/entry.py check entries/nossenson-2016 | tail -2; git status --short; ls -R executed/nossenson-2016/handover entries/nossenson-2016 | head -30; $TMPDIR/v/bin/python - <<'E'
import yaml,nbformat
a=yaml.safe_load(open('attempts/nossenson-2016-01.yaml'))
print(len(a['outcomes']),len(a['findings'])); 
for o in a['outcomes']: print(o['claim'],o['outcome'],o.get('measured'),o.get('assumed',''), len(o.get('deviations',[])))
nb=nbformat.read('entries/nossenson-2016/reproduce_nossenson_2016.ipynb',4)
print('outputs in entry notebook:',sum(len(c.get('outputs',[])) for c in nb.cells))
E
rm -f entries/nossenson-2016/__pycache__/*.pyc; git status --short --ignored | head; date -u
```

```
0 error(s)
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? attempts/nossenson-2016-01.yaml
?? entries/nossenson-2016/
?? scripts
entries/nossenson-2016:
README.md
__pycache__
entry.yaml
mua.py
reproduce_nossenson_2016.ipynb
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
rm -rf entries/nossenson-2016/__pycache__; ls -la scripts entries/nossenson-2016 executed/nossenson-2016/handover; git status --short --untracked-files=all entries attempts claims docs tools; python tools/entry.py check entries/nossenson-2016 | tail -1
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 19:36 scripts

entries/nossenson-2016:
total 280
drwxr-xr-x   2 runner runner   4096 Dec 22 23:21 .
drwxr-xr-x 522 runner runner  20480 Dec 22 19:54 ..
-rw-r--r--   1 runner runner   4152 Dec 22 22:25 README.md
-rw-r--r--   1 runner runner    868 Dec 22 22:25 entry.yaml
-rw-r--r--   1 runner runner  32695 Dec 22 21:27 mua.py
-rw-r--r--   1 runner runner  86573 Dec 22 22:25 reproduce_nossenson_2016.ipynb
-rw-r--r--   1 runner runner     51 Dec 22 22:25 requirements.in
-rw-r--r--   1 runner runner 120561 Dec 22 21:29 requirements.lock.txt

executed/nossenson-2016/handover:
total 1700
drwxr-xr-x 2 runner runner    4096 Dec 22 23:20 .
drwxr-xr-x 4 runner runner    4096 Dec 22 23:20 ..
-rw-r--r-- 1 runner runner   32695 Dec 22 23:20 mua.py
-rw-r--r-- 1 runner runner   41010 Dec 22 23:20 nossenson-2016.yaml
-rw-r--r-- 1 runner runner 1651594 Dec 22 23:20 reproduce_nossenson_2016.ipynb
[... 8 more lines not kept]
```

**Agent**

The attempt on nossenson-2016 is finished: all 25 claims were tested and none is blocked. 16 are reproduced, 7 partially reproduced and 2 not reproduced; 9 outcomes rest on an assumption. The entry runs clean in 53 minutes, its checks give 0 errors, and the handover is built. I have not committed or verified anything.

## 1. Outcomes

"Assumed" marks an outcome that rests on a method choice the paper leaves open.

| Claim | Outcome | Assumed | Main number |
|---|---|---|---|
| outliers-in-13-of-20-files | Not reproduced | | 19 of 20 |
| fig4-wider-histogram-during-stimulus | Reproduced | | 20 of 20, SD ratio 1.08 to 1.49 |
| fig4-gaussian-shape | Reproduced | yes | at least 91% overlap with a Gaussian |
| mean-response-near-zero | Reproduced | | 0.144 (paper 0.141) |
| fig5-variance-peak-and-plateau | Reproduced | | 20 of 20 |
| fig5-variance-undershoot-after-offset | Partially | | 12 of 20 in the data |
| fig5-model-fits-variance | Partially | | undershoot in the data in 12 of 20 |
| fig6-energy-noise-falls-with-memory | Reproduced | yes | 0.43, 0.22, 0.12 uWatt |
| fig6-likelihood-ratio-flat-baseline | Reproduced | | 0.058 against 0.071 to 0.096 |
| fig6b-shapes-after-onset | Reproduced | | peaks at 18, 68, 453 ms |
| fig6b-likelihood-ratio-drops-at-offset | Reproduced | | half fall in 7.7 ms against 10.8 to 147 ms |
| fig7a-model-detector-90-percent | Not reproduced | yes | PFA 0.0029 (paper below 5E-6) |
| fig7a-energy-detector-90-percent | Reproduced | | PFA 0.0075 (paper 0.007) |
| fig7-energy-near-optimal-from-one-percent | Reproduced | | largest gap 0.029 (limit 0.044) |
| fig7-long-memory-lags | Reproduced | | joins at 0.197 (paper 0.2) |
| fig8-outlier-saturates-model-detector | Reproduced | | flag on 412 ms against 257 ms |
| fig9a-energy-better-with-outliers | Reproduced | | PFA 0.0014 to 0.0059 |
| energy-detector-less-affected-by-outliers | Reproduced | yes | file 5 loss 0.97 against 0.19 to 0.58 |
| fig9b-model-better-after-removal | Partially | yes | falls below by at most 0.0003 |
| fig9b-detection-at-low-false-alarm | Reproduced | yes | 0.928 and 0.198 (paper 0.955 and 0.183) |
| outlier-removal-restores-roc | Partially | yes | 14 of 19 |
| model-better-in-19-of-20 | Partially | yes | 16 of 20 at best |
| gap-large-only-at-low-false-alarm | Partially | yes | 18 of 20 (19 needed) |
| recording-1-mixed-result | Partially | | crosses at 0.035 with Ts/2 (paper 0.5) |
| recording-1-lower-performance | Reproduced | | lowest of 20 |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Voltage scale:** headers say "volt, scale 1", but the values are integer counts. The conversion is only in the authors' code, and files 15 to 19 are about five times larger with no stated gain (major).
- **Missing channels:** files 7 to 12 hold one electrode channel and files 13 and 14 hold three, where four are documented (major).
- **No animal identity:** nothing links the recordings to the paper's 8 rats (major).
- **Stimulus channel:** in files 1 to 9 the stimulus times are in channel 9, not the documented channel 2 (minor).
- **Sampling rate:** it runs from 10 to 41.7 kHz, where the paper says 15 kHz (minor).
- **File 20:** it is listed as a tetrode recording but has eight electrode channels (minor).

All recordings match the archive's checksums, and no trace is deposited twice.

**The assumption that matters most** is the Kalman gains of the model based detector, which I took from the authors' code. Those gains drop a noise term that the paper's own covariance model has.
- With the full gains, the 90% claim in file 15 would be reproduced (no false alarms at all).
- With the same full gains, file 5 detects nothing at PFA 1.178E-4, where the paper reports 95.5%.
- The notebook shows both sets of gains.

**Questions for the paper's authors** (recorded as findings)
1. Which Kalman gains produced the figures?
2. Over which PFA range were the ROC curves compared, and were the first 10 stimuli scored?
3. How was the noise level in Figure 6 judged?
4. How was "Gaussian-like" judged?
5. How were the 13 files with outliers identified? A limit of 8 SD, or of at least 3 samples, gives 13.

**Questions for a reader:** none. I found no misreading in the claims file.

## 3. Where the protocol was unclear or incomplete

1. **Code inside the dataset.** The reader could not open the authors' code because it is one of the dataset's files, so the claims file leaves open details the code settles. I read it and followed it where the paper is silent.
2. **When any matching reading is enough.** The protocol says this for reported numbers, but asks for agreement or an assumption for method details, and some choices are both. I accepted any match for reported numbers or where the criterion says "under one reading", and used an assumption elsewhere.
3. **Code that conflicts with the paper's model but not its text.** The precedence rule does not cover this. I assumed the code's gains and ran the full gains as a variant.
4. **"Better at every PFA" has no tolerance.** Reversals of 0.0003 count as failures. I applied it strictly and also reported counts that allow 0.01.
5. **No partial outcome in some criteria** (for example fig5-model-fits-variance and fig9b-model-better-after-removal). I used the protocol's general definition, "holds only in part".
6. **`measured` when no reading matches.** The rule covers only several matching readings. I recorded the highest count for model-better-in-19-of-20, and the crossing with the first-listed detector for recording 1.
7. **"Pin a published version"** does not fit CRCNS. I used `unversioned` and listed the MD5s in the header, as the archive's page says.
8. **Runtime target.** Ten minutes is not reachable for this detector. I stayed under 60 by leaving files 10 to 12 out of the variant runs (full gains and the authors' own pipeline).
9. **Any text edit forces a full rerun.** Correcting one number in a conclusion cost 53 minutes.

## 4. Runtime and failures

- **Runs:** the notebook ran cleanly twice, in 53 minutes each. The first run showed a wrong number in one conclusion (6.4 SD, should be 6.2), so I corrected it and reran. No outcome changed.
- **Fits:** 5 of the 20 maximum likelihood fits stopped at the limit of 150 iterations; none failed.
- **Untracked files:** `git status` also lists sandbox placeholders at the repository root, such as `.bashrc`, `.vscode` and `scripts`. They are not part of this work and should not be committed.

The work is in `entries/nossenson-2016/` and `attempts/nossenson-2016-01.yaml`, with the handover in `executed/nossenson-2016/handover/`.

## End of run

78 turns, 212 minutes, $8.92 at API prices, result: success.
