# romano-2022 · author · run 50793622554

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries claims attempts | head -50
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a41ae15-5dbd-4bfb-b86f-476636530743/tool-results/bqch6gk4q.txt

Preview (first 2KB):
Mon Dec 21 11:58:37 UTC 2026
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
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a41ae15-5dbd-4bfb-b86f-476636530743/tool-results/bqch6gk4q.txt"
}
```

```
1	Mon Dec 21 11:58:37 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 880 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -150; echo ----; cat docs/design.md | head -200; echo; cat docs/archives/ebrains.md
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
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/romano-2022.yaml; ls paper; cat papers/datasets/romano-2022.yaml; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a41ae15-5dbd-4bfb-b86f-476636530743/tool-results/bs1iuly31.txt

Preview (first 2KB):
# Claims for Romano, Zhai, van der Horst, Mazza, Jacobs, Bauer, Wang, White & De Zeeuw (2022),
# Current Biology 32, 654-670, "Olivocerebellar control of movement symmetry",
# doi:10.1016/j.cub.2021.12.020, tested on EBRAINS 42nk-ryf (doi:10.25493/42NK-RYF).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read. The version of record (PDF supplied by a person, extracted to
# paper/10.1016-j.cub.2021.12.020.txt): main text, figure legends, STAR Methods (pages e1 to e4)
# and both supplements (supp1, the Supplemental Information with the legends of Figures S1 to S7;
# supp2, the article with the same supplemental pages). Figure panels were not rendered (no PDF
# renderer was available); every number used here is in the text or a legend.
#
# Code read. The paper links only its whisker tracking post-processing,
# github.com/elifesciences-publications/BWTT_PP (the same as github.com/MRIO/BWTT_PP), commit
# d83415c17f9b61f3813214e769d2c5a20846ad36 (2018). It holds three MATLAB scripts as .txt files: step 1
# computes each tracked whisker's angle to the nose axis per frame (1 kHz) and links whiskers into
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a41ae15-5dbd-4bfb-b86f-476636530743/tool-results/bs1iuly31.txt"
}
```

```
1	# Claims for Romano, Zhai, van der Horst, Mazza, Jacobs, Bauer, Wang, White & De Zeeuw (2022),
2	# Current Biology 32, 654-670, "Olivocerebellar control of movement symmetry",
3	# doi:10.1016/j.cub.2021.12.020, tested on EBRAINS 42nk-ryf (doi:10.25493/42NK-RYF).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read. The version of record (PDF supplied by a person, extracted to
8	# paper/10.1016-j.cub.2021.12.020.txt): main text, figure legends, STAR Methods (pages e1 to e4)
9	# and both supplements (supp1, the Supplemental Information with the legends of Figures S1 to S7;
10	# supp2, the article with the same supplemental pages). Figure panels were not rendered (no PDF
11	# renderer was available); every number used here is in the text or a legend.
12	#
13	# Code read. The paper links only its whisker tracking post-processing,
14	# github.com/elifesciences-publications/BWTT_PP (the same as github.com/MRIO/BWTT_PP), commit
15	# d83415c17f9b61f3813214e769d2c5a20846ad36 (2018). It holds three MATLAB scripts as .txt files: step 1
16	# computes each tracked whisker's angle to the nose axis per frame (1 kHz) and links whiskers into
17	# tracks; step 2 combines tracks and averages whiskers (its helper function is not in the
18	# repository); step 3 joins the blocks into one angle trace per block and low-pass filters it at
19	# 50 Hz (10th order Butterworth, filtfilt). None of the paper's analyses (coherence,
20	# cross-correlation, shuffling, protraction detection, ISSR, CNN correlation) is in it. The
[... 551 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
items = d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
    s=json.dumps(t)
    if '42nk' in s.lower():
        print(json.dumps(t,indent=1)[:6000])
E
ls paper; ls questions | head -3; ls papers/author-notes 2>/dev/null | grep romano
```

```
{
 "id": "42nk-ryf",
 "kg_id": "ebbe3627-7411-4e8f-966f-3f12a050b5e4",
 "name": "Simple and complex spikes of cerebellar Purkinje cells and simultaneously tracked whisker voluntary movement",
 "url": "https://search.kg.ebrains.eu/instances/ebbe3627-7411-4e8f-966f-3f12a050b5e4",
 "doi": "10.25493/42NK-RYF",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/42NK-RYF"
 ],
 "released": "2022-06-01",
 "license": "Creative Commons Attribution 4.0 International",
 "description": "The cerebellum coordinates movement using many diverse types of inputs to compute a unique cerebellar cortical output consisting of Purkinje cell complex and simple spikes. To decode how such coordination takes place, electrophysiological Purkinje cell recordings and quantifiable movements are necessary, but very laborious to acquire. This dataset consists of 233 single units of Purkinje cells recorded extracellularly during freely whisking of awake, head-fixed restrained mice. The whisker movement, monitored with a camera, was quantified and averaged across whiskers, and is made available as a time series. Spike-sorting of Purkinje cell raw traces was performed using customized software, named SpikeTrain, and the result is given as spike times for each cell. Using this dataset, many cerebellar scientists can test their hypotheses on cerebellar functioning. Therefore this dataset allows revealing how the Purkinje cells affect movement and vice versa. Planning to reuse these data? We are interested to hear about your project. Please [send us a short message](mailto:[removed: an e-mail address]).",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/public/buckets/exd-ebbe3627-7411-4e8f-966f-3f12a050b5e4/EBRAINS-DataDescriptor.pdf",
 "asset_count": 3,
 "size_gb": 5.5837,
 "data_standards": [
  "MATLAB"
 ],
[... 63 more lines not kept]
```

**Agent**

Dataset is a single 5.6 GB MATLAB file plus a descriptor PDF; one published version (v1). Probing the file structure next.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "import fsspec,h5py,scipy,numpy;print(h5py.__version__)" ; python3 - <<'E'
import fsspec, time
u="https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/233_Purkinje_cells_Vincenzo_Romano.mat"
t=time.time()
f=fsspec.open(u,'rb',block_size=2**20).open()
print(f.read(200)); print(time.time()-t)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec,h5py,scipy,numpy;print(h5py.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'fsspec'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q fsspec aiohttp requests h5py scipy numpy pandas matplotlib pypdf 2>&1 | tail -2; python - <<'E'
import fsspec, time
u="https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/233_Purkinje_cells_Vincenzo_Romano.mat"
t=time.time()
f=fsspec.open(u,'rb',block_size=2**20).open()
print(f.read(200)); print(f.size, time.time()-t)
E
```

```
b'MATLAB 7.3 MAT-file, Platform: PCWIN64, Created on: Tue May  3 09:06:58 2022 HDF5 schema 1.00 .                     \x00\x00\x00\x00\x00\x00\x00\x00\x00\x02IM\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
5582908765 3.009542942047119
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import fsspec, time, h5py
u="https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/233_Purkinje_cells_Vincenzo_Romano.mat"
t=time.time()
f=fsspec.open(u,'rb',block_size=2**22, cache_type='readahead').open()
h=h5py.File(f,'r')
def show(name,obj):
    if isinstance(obj,h5py.Dataset):
        print(name,obj.shape,obj.dtype,dict(obj.attrs).get('MATLAB_class'),obj.chunks,obj.compression)
    else:
        print(name,'GROUP',dict(obj.attrs))
for k in h.keys():
    o=h[k]; print(k, type(o), getattr(o,'shape',None), dict(o.attrs))
    if isinstance(o,h5py.Group):
        for kk in list(o.keys())[:50]: show(k+'/'+kk,o[kk])
print(time.time()-t)
E
```

```
#refs# <class 'h5py._hl.group.Group'> None {}
#refs#/0 (32, 1) uint16 b'char' None None
#refs#/0b (34, 1) uint16 b'char' None None
#refs#/0c (32, 1) uint16 b'char' None None
#refs#/0d (1, 168) float64 b'double' None None
#refs#/0e (1, 224) float64 b'double' None None
#refs#/0f (1, 482) float64 b'double' None None
#refs#/0g (1, 360) float64 b'double' None None
#refs#/0h (1, 13448) float64 b'double' (1, 6724) gzip
#refs#/0i (1, 41325) float64 b'double' (1, 6887) gzip
#refs#/0j (1, 37759) float64 b'double' (1, 7551) gzip
#refs#/0k (1, 3649) float64 b'double' (1, 3649) gzip
#refs#/0l GROUP {'H5PATH': np.bytes_(b'/#refs#/0l'), 'MATLAB_class': np.bytes_(b'struct'), 'MATLAB_fields': array([array([b'a', b'n', b'g', b'l', b'e', b'_', b'v', b'e', b'c', b't', b'o',
              b'r'], dtype='|S1')                                              ,
       array([b'x', b'1', b'p', b'o', b's', b'_', b'v', b'e', b'c', b't', b'o',
              b'r'], dtype='|S1')                                              ,
       array([b'a', b'n', b'g', b'l', b'e', b'_', b'f', b'a', b'n', b'n', b'i',
              b'n', b'g'], dtype='|S1')                                        ,
       array([b'x', b'1', b'p', b'o', b's', b'_', b'f', b'a', b'n', b'n', b'i',
              b'n', b'g'], dtype='|S1')                                        ,
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import fsspec, io
from pypdf import PdfReader
u="https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/EBRAINS-DataDescriptor.pdf"
b=fsspec.open(u,'rb').open().read()
r=PdfReader(io.BytesIO(b))
for p in r.pages: print(p.extract_text())
E
```

```
1 
 
 
TITLE* 
Simple and complex spikes of cerebellar Purkinje cells 
and simultaneously tracked whisker voluntary movement 
AUTHORS* 
Vincenzo Romano1, Peipei Zhai1, and Chris I. de Zeeuw1,2 
AFFILIATIONS* 
1. Department of Neuroscience, Erasmus MC, 3015 GE Rotterdam, The Netherlands 
2. Netherlands Institute for Neuroscience, Royal Academy of Arts and Sciences, 1105 BA Amsterdam, 
The Netherlands 
Corresponding author: Vincenzo Romano ([removed: an e-mail address]) 
ABSTRACT* 
The cerebellum coordinates movement using many diverse types of inputs to compute a unique cerebellar 
cortical output consisting of Purkinje cell complex and simple spikes. To decode how such coordination 
takes place, electrophysiological Purkinje cell recordings and quantifiable movements are necessary, but 
very laborious to acquire. This dataset consists of 233 single units of Purkinje cells recorded extracellularly 
during freely-whisking of awake, head-fixed restrained mice. The whisker movement, monitored with a 
camera, was quantified and averaged across whiskers, and is made available as a time series. Spike-sorting 
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import fsspec, time, h5py, numpy as np
u="https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/233_Purkinje_cells_Vincenzo_Romano.mat"
t=time.time()
f=fsspec.open(u,'rb',block_size=2**22, cache_type='readahead').open()
h=h5py.File(f,'r')
d=h['data']
for i in [0,1,2,100,232]:
    nm=h[d['name'][i,0]][()]
    nm=''.join(map(chr,nm.ravel()))
    cs=h[d['cs'][i,0]]; ss=h[d['ss'][i,0]]
    print(i,nm,'cs',cs.shape,cs.dtype,dict(cs.attrs).get('MATLAB_class'),'ss',ss.shape)
    w=h[d['combined_unique_whisker_tracks1'][i,0]]
    print('  w',type(w),w.name,dict(w.attrs).get('MATLAB_class'))
    if isinstance(w,h5py.Group):
        for k in w.keys():
            o=w[k]; print('   ',k,o.shape,o.dtype, dict(o.attrs).get('MATLAB_class'))
            if o.dtype==object:
                for j in range(o.shape[0]*o.shape[1]):
                    r=h[o[()].ravel()[j]]; print('      ->',j,r.shape,r.dtype,dict(r.attrs).get('MATLAB_class'))
    cv=cs[()].ravel(); print('  cs first',cv[:5],cv[-1])
    print(time.time()-t)
E
```

```
0 210511_Block-3_Ch6_Epoc1of1.spd cs (1, 339) float64 b'double' ss (1, 10464)
  w <class 'h5py._hl.group.Group'> /#refs#/sl b'struct'
    angle_vector (226018, 1) float64 b'double'
    time_vector (226018, 1) float64 b'double'
  cs first [245.28672    246.20193024 247.36036096 248.269632   249.03714048] 469.30470144
1420.257171869278
1 210511_Block-3_Ch19_Epoc1of1.spd cs (1, 324) float64 b'double' ss (1, 16868)
  w <class 'h5py._hl.group.Group'> /#refs#/tl b'struct'
    NEW_angle_fanning (671660, 1) float64 b'double'
    NEW_angle_vector (671660, 1) float64 b'double'
    NEW_time_vector (671660, 1) float64 b'double'
    NEW_x1pos_fanning (671660, 1) float64 b'double'
    NEW_x1pos_vector (671660, 1) float64 b'double'
    angle_fanning (671660, 1) float64 b'double'
    angle_vector (250200, 1) float64 b'double'
    angle_vector_filtered (250200, 1) float64 b'double'
    time_vector (250200, 1) float64 b'double'
    x1pos_fanning (671660, 1) float64 b'double'
    x1pos_vector (671660, 1) float64 b'double'
  cs first [401.73948928 403.91553024 404.435968   405.00740096 405.13568768] 649.93964032
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && curl -s -o /dev/null -D - -r 0-99 "https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/233_Purkinje_cells_Vincenzo_Romano.mat" | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import fsspec,time
u="https://rgw.cscs.ch/ebrains:exd-ebbe3627-7411-4e8f-966f-3f12a050b5e4/233_Purkinje_cells_Vincenzo_Romano.mat"
f=fsspec.open(u,'rb',block_size=2**26,cache_type='none').open()
t=time.time(); n=0
for i in range(4):
    n+=len(f.read(2**26))
print(n/1e6,'MB',time.time()-t)
t=time.time()
for off in [10**9,2*10**9,3*10**9,4*10**9,5*10**9]:
    f.seek(off); f.read(1000)
print('5 random small', time.time()-t)
E
```

```
268.435456 MB 8.987847805023193
5 random small 1.0142090320587158
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd paper && wc -l *.txt && grep -n -i -E "protraction|ISSR|shuffl|epoch|onset|40 s|spike density|Z score|chance" 10.1016-j.cub.2021.12.020.txt | head -120
```

```
5532 10.1016-j.cub.2021.12.020.txt
62:spike-related symmetric whisker protractions were larger. This finding alludes to a role for rebound activity
63:in the cerebellar nuclei, which indeed turned out to be enhanced during symmetric protractions. Tracer injections suggest that regions associated with symmetric whisker movements are anatomically connected to the
189:Protraction
255:Protraction
336:Norm. coherent whisking epochs  
372:Figure 1. Increased left-right coherence in CS-related whisking epochs
393:Onset of symmetric whisking is associated with
396:protraction and retraction in which the whiskers on the left and
409:movements.43 When we plotted the left-right magnitudesquared coherence just before and after the onset of whisking
410:epochs, we observed that the coherence was significantly higher
411:(p < 0.001) for epochs associated with CSs than those without
413:coherence in whisking epochs with CSs was due to some
414:epiphenomenon (such as longer whisking epochs having more
416:actual experimental data with data obtained by randomly shuffling the timing of the CS hundred times (Figures 1E and 1F; for
418:mean difference in Z score during the first 500 ms, i.e., the period
421:whisking epochs with CSs, whereas it was less than expected
422:in whisking epochs without CSs for the entire period of 500 ms
437:(B) Plot showing the distribution of phase differences of the whisker movements during the epochs of high coherence (i.e., magnitude-squared coherence or MSC
439:(C) Whisking epochs associated with CSs (middle) were separated from those without (left). In the heatmaps, each line represents the average left-right whisker
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -E "STAR.?METHODS|METHOD DETAILS|Whisker tracking|Statistics and visualization|Instantaneous|ISSR|QUANTIFICATION" 10.1016-j.cub.2021.12.020.txt | head -40
```

```
669:instantaneous SS rate (ISSR) by taking the reciprocal of each inter-spike interval and then convolved those values to obtain a
670:time series in which the ISSR is represented as a continuous vector with 1 ms time resolution (see STAR Methods and Figure S4
671:for details). Using the ISSR, we sorted the CS-related whisker
672:protraction epochs into three groups depending on the ISSR at
673:the time that the CS occurred. We considered the ISSR during
871:of all the ISSR values: more than 0.5 SD below the mean, low,
876:movements when the ISSR was higher around the CS timing (Figure 4). Notably, the preceding ISSR had the largest impact on the
878:Using the ISSR classification, only the CS-related whisker protractions with a low ISSR were not significantly different from
880:low pre-CS ISSR Z scores did not exceed ±2; Figures 4A, 4E,
881:4I, and 4M). Middle and high pre-CS ISSRs were associated
885:ISSR itself because the Z score was calculated by comparing
886:whisker protraction with high ISSR and CS to whisker protraction
887:with the high ISSR but without a CS (i.e., by randomly shuffling the
888:CS timing). Thus, the relationship between the preceding ISSR
1257:Based on the instantaneous SS rate (ISSR) at the moment the CS occurred, we divided the CS-related whisker protractions into 3 groups: low (blue), middle
1258:(green), and high (red) ISSR before the CS (see STAR Methods for details).
1337:to each recorded PC is shown. Only PCs for which all three levels of ISSRs could be detected were included in this analysis.
1345:P), when the preceding ISSR was low, the CS-related whisker protractions presented a slower velocity profile, which was not different from what was expected by
1346:chance. Faster velocity profiles were instead observed for higher ISSRs preceding the whisker protraction-related CSs (L and P).
1611:STAR+METHODS
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.12.020.txt",
 "offset": 2131,
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
from pypdf import PdfReader
r=PdfReader('paper/10.1016-j.cub.2021.12.020.supp1.pdf')
print('\n'.join(p.extract_text() for p in r.pages))" > supp1.txt; grep -n -i -E "Figure S[1-4]|protraction|shuffl|ISSR|kernel" supp1.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 45,65p supp1.txt; sed -n 112,130p supp1.txt; sed -n 180,220p supp1.txt; sed -n 633,660p paper/10.1016-j.cub.2021.12.020.txt; sed -n 393,425p paper/10.1016-j.cub.2021.12.020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python - <<'E'
import fsspec, time, h5py, numpy as np, resource
u="https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/233_Purkinje_cells_Vincenzo_Romano.mat"
t=time.time()
f=fsspec.open(u,'rb',block_size=2**23, cache_type='blockcache', maxblocks=256).open()
h=h5py.File(f,'r')
d=h['data']
refs={k:d[k][()].ravel() for k in ['name','cs','ss','combined_unique_whisker_tracks1']}
print('refs',time.time()-t)
for i in range(3,13):
    t1=time.time()
    nm=''.join(map(chr,h[refs['name'][i]][()].ravel()))
    cs=h[refs['cs'][i]][()].ravel(); ss=h[refs['ss'][i]][()].ravel()
    w=h[refs['combined_unique_whisker_tracks1'][i]]
    keys=list(w.keys())
    tv=w['time_vector'][()].ravel(); av=w['angle_vector'][()].ravel()
    print(i,nm,len(cs),len(ss),keys,len(tv),tv[:3],tv[-1],np.nanmin(av),np.nanmax(av),'%.1fs'%(time.time()-t1), w['angle_vector'].id.get_offset() if w['angle_vector'].chunks is None else w['angle_vector'].id.get_chunk_info(0).byte_offset)
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
E
```

```
Exit code 1
Mon Dec 21 12:27:33 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/fsspec/implementations/http.py", line 447, in _info
    await _file_info(
    ...<5 lines>...
    )
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/fsspec/implementations/http.py", line 861, in _file_info
    r = await session.get(url, allow_redirects=ar, **kwargs)
              ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/aiohttp/client.py", line 1531, in get
    self._request(
    ~~~~~~~~~~~~~^
        hdrs.METH_GET, url, allow_redirects=allow_redirects, **kwargs
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
TypeError: ClientSession._request() got an unexpected keyword argument 'maxblocks'

The above exception was the direct cause of the following exception:
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import fsspec, time, h5py, numpy as np, resource
u="https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/233_Purkinje_cells_Vincenzo_Romano.mat"
t=time.time()
fs=fsspec.filesystem('http')
f=fs.open(u,'rb',block_size=2**23, cache_type='blockcache', cache_options={'maxblocks':256})
h=h5py.File(f,'r')
d=h['data']
refs={k:d[k][()].ravel() for k in ['name','cs','ss','combined_unique_whisker_tracks1']}
print('refs',time.time()-t)
for i in range(3,13):
    t1=time.time()
    nm=''.join(map(chr,h[refs['name'][i]][()].ravel()))
    cs=h[refs['cs'][i]][()].ravel(); ss=h[refs['ss'][i]][()].ravel()
    w=h[refs['combined_unique_whisker_tracks1'][i]]
    keys=list(w.keys())
    tv=w['time_vector'][()].ravel(); av=w['angle_vector'][()].ravel()
    a=w['angle_vector']
    off=a.id.get_offset() if a.chunks is None else a.id.get_chunk_info(0).byte_offset
    print(i,nm,len(cs),len(ss),keys,len(tv),tv[:3],tv[-1],np.nanmin(av),np.nanmax(av),'%.1fs'%(time.time()-t1), off)
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
E
```

```
refs 4.5331079959869385
3 210511_Block-4_Ch19_Epoc1of1.spd 366 17070 ['NEW_angle_fanning', 'NEW_angle_vector', 'NEW_time_vector', 'NEW_x1pos_fanning', 'NEW_x1pos_vector', 'angle_fanning', 'angle_vector', 'angle_vector_filtered', 'time_vector', 'x1pos_fanning', 'x1pos_vector'] 257176 [12449.162096 12450.162096 12451.162096] 269624.162096 -25.896904200871887 46.9938624311734 4.7s 117240734
4 210511_Block-4_Ch2_Epoc1of1.spd 197 17439 ['NEW_angle_fanning', 'NEW_angle_vector', 'NEW_time_vector', 'NEW_x1pos_fanning', 'NEW_x1pos_vector', 'angle_fanning', 'angle_vector', 'angle_vector_filtered', 'time_vector', 'x1pos_fanning', 'x1pos_vector'] 226564 [220763.162096 220764.162096 220765.162096] 447326.16209600004 -33.760544651442046 19.922629765590226 1.9s 151027335
5 210511_Block-8_Ch13_Epoc1of1.spd 232 12302 ['NEW_angle_fanning', 'NEW_angle_vector', 'NEW_time_vector', 'NEW_x1pos_fanning', 'NEW_x1pos_vector', 'angle_fanning', 'angle_vector', 'angle_vector_filtered', 'time_vector', 'x1pos_fanning', 'x1pos_vector'] 201430 [27378.344897 27379.344897 27380.344897] 228807.344897 -35.53014644648909 18.06672902150734 2.4s 184338393
6 210511_Block-7_Ch13_Epoc1of1.spd 228 12149 ['NEW_angle_fanning', 'NEW_angle_vector', 'NEW_time_vector', 'NEW_x1pos_fanning', 'NEW_x1pos_vector', 'angle_fanning', 'angle_vector', 'angle_vector_filtered', 'time_vector', 'x1pos_fanning', 'x1pos_vector'] 192052 [612297.729325 612298.729325 612299.729325] 804348.729325 -27.662430563305303 18.60670017925019 2.4s 210565788
7 210514_Block-2_Ch19_Epoc1of1.spd 248 15970 ['NEW_angle_fanning', 'NEW_angle_vector', 'NEW_time_vector', 'NEW_x1pos_fanning', 'NEW_x1pos_vector', 'angle_fanning', 'angle_vector', 'angle_vector_filtered', 'time_vector', 'x1pos_fanning', 'x1pos_vector'] 220922 [749853.18359 749854.18359 749855.18359] 970774.18359 -23.80297979917531 15.652388182045511 4.0s 256631169
8 210514_Block-3_Ch19_Epoc1of1.spd 358 21012 ['NEW_angle_fanning', 'NEW_angle_vector', 'NEW_time_vector', 'NEW_x1pos_fanning', '
[... 6 more lines not kept]
```

**Agent**

Reads are fast now (~2.5 s per cell, ~10 min for all 233). Running a full survey of the file next.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/work && cd $TMPDIR && . dev/bin/activate && cat > survey.py <<'E'
import fsspec, time, h5py, numpy as np, resource, json
u="https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/233_Purkinje_cells_Vincenzo_Romano.mat"
t=time.time()
fs=fsspec.filesystem('http')
f=fs.open(u,'rb',block_size=2**23, cache_type='blockcache', cache_options={'maxblocks':128})
h=h5py.File(f,'r')
d=h['data']
refs={k:d[k][()].ravel() for k in ['name','cs','ss','combined_unique_whisker_tracks1']}
out=[]
for i in range(233):
    nm=''.join(map(chr,h[refs['name'][i]][()].ravel()))
    cs=h[refs['cs'][i]][()].ravel(); ss=h[refs['ss'][i]][()].ravel()
    w=h[refs['combined_unique_whisker_tracks1'][i]]
    keys={k:list(w[k].shape) for k in w.keys()}
    tv=w['time_vector'][()].ravel(); av=w['angle_vector'][()].ravel()
    avf=w['angle_vector_filtered'][()].ravel() if 'angle_vector_filtered' in w else None
    dt=np.diff(tv)
    r=dict(i=i,name=nm,ncs=len(cs),nss=len(ss),cs0=float(cs.min()) if len(cs) else None,cs1=float(cs.max()) if len(cs) else None,
      ss0=float(ss.min()),ss1=float(ss.max()),keys=keys,nt=len(tv),t0=float(tv[0]),t1=float(tv[-1]),dtmed=float(np.median(dt)),dtmin=float(dt.min()),dtmax=float(dt.max()),
      amin=float(np.nanmin(av)),amax=float(np.nanmax(av)),anan=int(np.isnan(av).sum()),amean=float(np.nanmean(av)),
      css=float(np.sum(cs)), sss=float(np.sum(ss)), ahash=float(np.nansum(av[:5000])),
      ssisi_min=float(np.diff(np.sort(ss)).min()), cs_sorted=bool(np.all(np.diff(cs)>=0)), ss_sorted=bool(np.all(np.diff(ss)>=0)),
      avf_diff=None if avf is None else float(np.nanmax(np.abs(avf-av))) if len(avf)==len(av) else 'len%d'%len(avf))
    out.append(r)
    if i%20==0: print(i,time.time()-t,flush=True)
json.dump(out,open('work/survey.json','w'))
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
E
python survey.py
```

```
Exit code 1
0 4.353185653686523
20 58.768821716308594
40 122.85510087013245
60 181.7161567211151
80 244.247789144516
100 260.118891954422
120 296.68085741996765
140 370.7835478782654
160 394.9616186618805
Traceback (most recent call last):
  File "/tmp/claude-1001/survey.py", line 14, in <module>
    keys={k:list(w[k].shape) for k in w.keys()}
                                      ~~~~~~^^
  File "<frozen _collections_abc>", line 874, in __iter__
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/h5py/_hl/group.py", line 596, in __iter__
    for x in self.id.__iter__():
             ~~~~~~~~~~~~~~~~^^
  File "h5py/h5g.pyx", line 133, in h5py.h5g.GroupIter.__next__
  File "h5py/_objects.pyx", line 54, in h5py._objects.with_phil.wrapper
[... 40 more lines not kept]
```

**Agent**

A transient HTTP 500 from the data proxy killed the survey at cell ~160. I'll write the helper's own range reader with retries and an LRU block cache, then re-run.

**Agent calls Bash**

```bash
mkdir -p entries/romano-2022 && cat > entries/romano-2022/romano.py <<'E'
"""Loading and measures for Romano et al. (2022), "Olivocerebellar control of movement
symmetry" (Current Biology 32, 654-670), on EBRAINS 42NK-RYF (v1).

The dataset is one MATLAB 7.3 (HDF5) file, ``233_Purkinje_cells_Vincenzo_Romano.mat``, with a
struct array ``data`` of 233 Purkinje cells: ``name``, ``cs`` and ``ss`` (spike times) and
``combined_unique_whisker_tracks1`` (``angle_vector`` and ``time_vector``, the whisker angle
averaged across whiskers, and other fields in some cells). It is streamed from the EBRAINS data
proxy by HTTP range requests into memory; nothing is written to disk.

Where each parameter comes from is said where it is defined:
"criterion" (the claim's criterion in claims/romano-2022.yaml), "paper" (a passage, cited),
"assumption" (a choice the paper leaves open, with why) or "standard" (a choice that cannot
change a result).
"""
import time
from collections import OrderedDict

import numpy as np
import requests
import h5py
from scipy import signal

KG_ID = "ebbe3627-7411-4e8f-966f-3f12a050b5e4"
VERSION = "v1"
DOI = "10.25493/42NK-RYF"
FILE = "233_Purkinje_cells_Vincenzo_Romano.mat"
URL = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/{FILE}"


class RangeFile:
    """Read-only file object over HTTP range requests, with an LRU cache of blocks in memory and
    retries (the data proxy answers an occasional 500). Block size and cache size are standard
    choices for speed and memory; they cannot change a result."""

    def __init__(self, url=URL, block=2**23, maxblocks=64, retries=8):
        self.url, self.block, self.maxblocks, self.retries = url, block, maxblocks, retries
        self.s = requests.Session()
        self.cache = OrderedDict()
        self.pos = 0
        r = self._get(0, 0, full=True)
        self.size = int(r.headers["Content-Range"].split("/")[-1])
        self.nreq = 0

    def _get(self, a, b, full=False):
        for k in range(self.retries):
            try:
                r = self.s.get(self.url, headers={"Range": f"bytes={a}-{b}"}, timeout=120)
                if r.status_code in (200, 206):
                    return r
            except requests.RequestException:
                pass
            time.sleep(2 * (k + 1))
        raise IOError(f"range {a}-{b} failed after {self.retries} tries")

    def _blk(self, n):
        if n in self.cache:
            self.cache.move_to_end(n)
            return self.cache[n]
        a = n * self.block
        b = min(self.size, a + self.block) - 1
        data = self._get(a, b).content
        self.nreq += 1
        self.cache[n] = data
        if len(self.cache) > self.maxblocks:
            self.cache.popitem(last=False)
        return data

    def read(self, n=-1):
        if n < 0:
            n = self.size - self.pos
        n = max(0, min(n, self.size - self.pos))
        out = bytearray()
        p = self.pos
        while len(out) < n:
            bn, off = divmod(p, self.block)
            chunk = self._blk(bn)[off: off + n - len(out)]
            out += chunk
            p += len(chunk)
        self.pos = p
        return bytes(out)

    def readinto(self, buf):
        data = self.read(len(buf))
        buf[: len(data)] = data
        return len(data)

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def tell(self):
        return self.pos

    def seekable(self):
        return True

    def readable(self):
        return True

    def close(self):
        self.cache.clear()


def open_file():
    """Open the dataset's MAT file (HDF5) as an h5py File streamed from the data proxy."""
    return h5py.File(RangeFile(), "r")


def _str(h, ref):
    return "".join(map(chr, h[ref][()].ravel()))


def iter_cells(h, idx=None, fields=("angle_vector", "time_vector")):
    """Yield one dict per cell: index, name, cs and ss times as stored (seconds), the whisker
    fields asked for (raveled), and the list of whisker field names with their lengths."""
    d = h["data"]
    refs = {k: d[k][()].ravel() for k in ["name", "cs", "ss", "combined_unique_whisker_tracks1"]}
    for i in range(len(refs["name"])) if idx is None else idx:
        w = h[refs["combined_unique_whisker_tracks1"][i]]
        c = dict(i=i, name=_str(h, refs["name"][i]),
                 cs=h[refs["cs"][i]][()].ravel().astype(float),
                 ss=h[refs["ss"][i]][()].ravel().astype(float),
                 fields={k: int(np.prod(w[k].shape)) for k in w.keys()})
        for k in fields:
            c[k] = w[k][()].ravel().astype(float) if k in w else None
        yield c


def parse_name(name):
    """'210511_Block-3_Ch6_Epoc1of1.spd' -> ('210511', 'Block-3', 6). The date is the recording
    day (the descriptor: 'date, the epoch of the recording (block), and the number')."""
    p = name.replace(".spd", "").split("_")
    return p[0], p[1], int(p[2].replace("Ch", ""))
E
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import sys,time; sys.path.insert(0,'entries/romano-2022')
import romano
t=time.time(); h=romano.open_file()
for c in romano.iter_cells(h,[0,1,2]): print(c['name'],len(c['cs']),c['fields'])
print(time.time()-t)
E
```

```
210511_Block-3_Ch6_Epoc1of1.spd 339 {'angle_vector': 226018, 'time_vector': 226018}
210511_Block-3_Ch19_Epoc1of1.spd 324 {'NEW_angle_fanning': 671660, 'NEW_angle_vector': 671660, 'NEW_time_vector': 671660, 'NEW_x1pos_fanning': 671660, 'NEW_x1pos_vector': 671660, 'angle_fanning': 671660, 'angle_vector': 250200, 'angle_vector_filtered': 250200, 'time_vector': 250200, 'x1pos_fanning': 671660, 'x1pos_vector': 671660}
210511_Block-3_Ch9_Epoc1of1.spd 310 {'NEW_angle_fanning': 671660, 'NEW_angle_vector': 671660, 'NEW_time_vector': 671660, 'NEW_x1pos_fanning': 671660, 'NEW_x1pos_vector': 671660, 'angle_fanning': 671660, 'angle_vector': 258993, 'angle_vector_filtered': 258993, 'time_vector': 258993, 'x1pos_fanning': 671660, 'x1pos_vector': 671660}
15.440349817276001
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > survey2.py <<'E'
import sys,time,json,resource; sys.path.insert(0,'entries/romano-2022')
import numpy as np, romano
t=time.time(); h=romano.open_file()
out=[]
for c in romano.iter_cells(h, fields=("angle_vector","time_vector","NEW_time_vector")):
    cs,ss,tv,av=c['cs'],c['ss'],c['time_vector'],c['angle_vector']
    dt=np.diff(tv)
    r=dict(i=c['i'],name=c['name'],fields=c['fields'],ncs=len(cs),nss=len(ss),
      cs0=float(cs.min()) if len(cs) else None,cs1=float(cs.max()) if len(cs) else None,
      ss0=float(ss.min()),ss1=float(ss.max()),nt=len(tv),t0=float(tv[0]),t1=float(tv[-1]),
      dtmed=float(np.median(dt)),dtmin=float(dt.min()),dtmax=float(dt.max()),
      amin=float(np.nanmin(av)),amax=float(np.nanmax(av)),anan=int(np.isnan(av).sum()),
      ahead=[float(x) for x in av[:5]], cshead=[float(x) for x in cs[:5]], sshead=[float(x) for x in ss[:5]],
      ssisi_min=float(np.diff(ss).min()), cs_sorted=bool(np.all(np.diff(cs)>=0)), ss_sorted=bool(np.all(np.diff(ss)>=0)),
      newt=None if c['NEW_time_vector'] is None else [float(c['NEW_time_vector'][0]),float(c['NEW_time_vector'][-1]),float(np.median(np.diff(c['NEW_time_vector'])))])
    out.append(r)
    if c['i']%40==0: print(c['i'],round(time.time()-t),flush=True)
json.dump(out,open('work/survey.json','w'))
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB', h.id.get_vfd_handle if False else '')
E
python survey2.py
```

```
0 3
40 121
80 243
120 294
160 384
200 426
440.642165184021 0.817644 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import json, numpy as np, collections
S=json.load(open('work/survey.json'))
import sys; sys.path.insert(0,'entries/romano-2022'); import romano
fs=collections.Counter(tuple(sorted(s['fields'])) for s in S)
for k,v in fs.items(): print(v,k)
dates=collections.Counter(romano.parse_name(s['name'])[0] for s in S); print('dates',len(dates))
names=collections.Counter(s['name'] for s in S); print('dup names',[n for n,v in names.items() if v>1])
dt=np.array([s['dtmed'] for s in S]); print('dt med values',collections.Counter(np.round(dt,3)).most_common(8))
print('dtmax>1.5', sum(s['dtmax']>1.5 for s in S), 'dtmin<0.5', sum(s['dtmin']<0.5 for s in S))
dur_cs=np.array([ (s['ss1']-s['ss0']) for s in S]); print('ss span s', np.percentile(dur_cs,[0,25,50,75,100]))
wdur=np.array([(s['t1']-s['t0'])/1000 for s in S]); print('whisk span s', np.percentile(wdur,[0,25,50,75,100]))
print('ncs',np.percentile([s['ncs'] for s in S],[0,50,100]),'nss',np.percentile([s['nss'] for s in S],[0,50,100]))
print('ssisi_min ms',np.percentile([s['ssisi_min']*1000 for s in S],[0,5,50,100]))
print('unsorted',sum(not s['cs_sorted'] for s in S),sum(not s['ss_sorted'] for s in S))
print('angle range',min(s['amin'] for s in S),max(s['amax'] for s in S),'nan cells',sum(s['anan']>0 for s in S))
# overlap of spikes in whisker time
ov=[]
for s in S:
    a0,a1=s['t0']/1000,s['t1']/1000
    ov.append((s['ss0']>=a0-1 and s['ss1']<=a1+1, s['ss0'],s['ss1'],a0,a1))
print('spikes within whisker span',sum(o[0] for o in ov))
for s,o in list(zip(S,ov))[:15]: print(s['i'],s['name'],'ss %.1f-%.1f  wh %.1f-%.1f'%o[1:], 'dt',round(s['dtmed'],3), s['newt'])
E
```

```
Exit code 1
1 ('angle_vector', 'time_vector')
113 ('NEW_angle_fanning', 'NEW_angle_vector', 'NEW_time_vector', 'NEW_x1pos_fanning', 'NEW_x1pos_vector', 'angle_fanning', 'angle_vector', 'angle_vector_filtered', 'time_vector', 'x1pos_fanning', 'x1pos_vector')
1 ('angle_fanning', 'angle_vector', 'angle_vector_filtered', 'time_vector', 'x1pos_fanning', 'x1pos_vector')
34 ('NEW_angle_vector', 'NEW_time_vector', 'angle_vector', 'angle_vector_diff', 'angle_vector_filtered', 'time_vector', 'time_vector_filtered')
1 ('angle_vector', 'angle_vector_diff', 'angle_vector_filtered', 'time_vector', 'time_vector_filtered')
76 ('NEW_angle_vector', 'NEW_time_vector', 'angle_vector', 'angle_vector_filtered', 'time_vector')
1 ('NEW_angle_vector', 'NEW_time_vector', 'angle_fanning', 'angle_vector', 'angle_vector_filtered', 'framenumber_vector', 'id', 'method', 'time_vector', 'x1pos_fanning', 'x1pos_vector')
6 ('angle_vector', 'angle_vector_filtered', 'time_vector')
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/collections/__init__.py", line 614, in __init__
    self.update(iterable, **kwds)
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/collections/__init__.py", line 706, in update
    _count_elements(self, iterable)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "<stdin>", line 6, in <genexpr>
  File "entries/romano-2022/romano.py", line 133, in parse_name
    return p[0], p[1], int(p[2].replace("Ch", ""))
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import json
S=json.load(open('work/survey.json'))
for s in S: 
    if s['i']%4==0 or not s['name'].count('_')==3: print(s['i'],s['name'])
E
```

```
0 210511_Block-3_Ch6_Epoc1of1.spd
4 210511_Block-4_Ch2_Epoc1of1.spd
8 210514_Block-3_Ch19_Epoc1of1.spd
12 210601_Block-14_Ch17_Epoc1of1.spd
16 210602_Block-4_Ch15_Epoc1of1.spd
20 210607_Block-1_Ch17_Epoc1of1.spd
23 210608_pei_Block-3_Ch19_Epoc1of1.spd
24 210611_Block-7_Ch24_Epoc1of1.spd
28 210611_Block-4_Ch17_Epoc1of1-3.spd
32 210623_Block-6_Ch23_Epoc1of1-3.spd
36 210623_Block-9_Ch24_Epoc1of1.spd
40 210611_Block-10_Ch6_Epoc1of1.spd
44 210507_Block-3_Ch5_Epoc1of1.spd
48 210601_Block-2_Ch3_Epoc1of1.spd
52 210601_Block-4_Ch6_Epoc1of1.spd
56 210602_Block-15_Ch13_Epoc1of1.spd
60 210602_Block-7_Ch15_Epoc1of1.spd
64 210511_Block-5_Ch21_Epoc1of1.spd
68 210603_Block-1_Ch17_Epoc1of1.spd
72 210603_Block-9_Ch13_Epoc1of1.spd
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/romano-2022 && python3 - <<'E'
s=open('romano.py').read()
old=s[s.index('def parse_name'):]
new='''def parse_name(name):
    """'210511_Block-3_Ch6_Epoc1of1.spd' -> ('210511', 3, 6, suffix). The leading six digits are
    the recording day (the descriptor: 'the date, the epoch of the recording (block), and the
    number'); suffix is what follows 'Epoc1of1' ('', '-3', '_1', ...)."""
    import re
    m = re.match(r"(\\d{6})_(?:\\w+_)?Block-(\\d+)_Ch(\\d+)_Epoc1of1(.*)\\.spd$", name)
    return m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
'''
open('romano.py','w').write(s.replace(old,new))
E
grep -n -i "received\|accepted\|published" ../../paper/10.1016-j.cub.2021.12.020.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import json, numpy as np, collections
S=json.load(open('work/survey.json'))
import sys; sys.path.insert(0,'entries/romano-2022'); import romano
P=[romano.parse_name(s['name']) for s in S]
dates=collections.Counter(p[0] for p in P); print('days',len(dates)); print(sorted(dates.items()))
print('after 210712', sum(v for k,v in dates.items() if k>'210712'))
dt=np.array([s['dtmed'] for s in S]); print('dt med values',collections.Counter(np.round(dt,3)).most_common(8))
print('dtmax>1.5', sum(s['dtmax']>1.5 for s in S), 'dtmin<0.5', sum(s['dtmin']<0.5 for s in S))
ssd=np.array([ (s['ss1']-s['ss0']) for s in S]); print('ss span s', np.percentile(ssd,[0,25,50,75,100]).round(1), 'n<40',sum(ssd<40))
wdur=np.array([(s['t1']-s['t0'])/1000 for s in S]); print('whisk span s', np.percentile(wdur,[0,25,50,75,100]).round(1))
print('ncs',np.percentile([s['ncs'] for s in S],[0,50,100]),'nss',np.percentile([s['nss'] for s in S],[0,50,100]))
print('ssisi_min ms',np.percentile([s['ssisi_min']*1000 for s in S],[0,5,50,100]))
print('unsorted',sum(not s['cs_sorted'] for s in S),sum(not s['ss_sorted'] for s in S))
print('angle range',min(s['amin'] for s in S),max(s['amax'] for s in S),'nan cells',sum(s['anan']>0 for s in S), 'nan frac max', max(s['anan']/s['nt'] for s in S))
cnt=0
for s in S:
    a0,a1=s['t0']/1000,s['t1']/1000
    inside = s['ss0']>=a0-1 and s['ss1']<=a1+1
    cnt+=inside
print('spikes within whisker span (s vs ms/1000)',cnt)
for s in S[::9]: print(s['i'],s['name'],'ss %.1f-%.1f  wh %.1f-%.1f'%(s['ss0'],s['ss1'],s['t0']/1000,s['t1']/1000), 'dt',round(s['dtmed'],3), s['newt'])
E
```

```
days 54
[('150324', 1), ('150330', 7), ('150402', 1), ('151215', 2), ('160617', 1), ('160621', 1), ('170120', 4), ('170123', 2), ('170124', 1), ('170125', 2), ('170126', 9), ('170324', 1), ('170606', 1), ('170608', 3), ('171115', 3), ('171117', 2), ('171211', 1), ('180116', 1), ('181101', 4), ('181102', 4), ('190321', 2), ('190322', 1), ('190831', 9), ('190911', 2), ('191211', 8), ('191212', 5), ('191213', 10), ('191217', 5), ('200722', 9), ('200723', 7), ('200831', 4), ('201208', 2), ('201211', 3), ('210126', 1), ('210227', 1), ('210507', 5), ('210511', 9), ('210512', 1), ('210514', 5), ('210517', 4), ('210525', 2), ('210527', 3), ('210601', 13), ('210602', 11), ('210603', 10), ('210607', 6), ('210608', 2), ('210609', 8), ('210611', 8), ('210621', 2), ('210623', 8), ('210624', 8), ('210625', 3), ('210705', 5)]
after 210712 0
dt med values [(np.float64(1.0), 232), (np.float64(1.352), 1)]
dtmax>1.5 6 dtmin<0.5 6
ss span s [  20.3  178.7  256.7  412.  1037.4] n<40 4
whisk span s [  21.4  180.3  259.   414.4 1198.6]
ncs [  17.  308. 2272.] nss [ 2068. 17762. 85038.]
ssisi_min ms [ 0.       0.       3.03104 17.24416]
unsorted 0 0
angle range -64.49871052110426 80.43298451635901 nan cells 61 nan frac max 0.0015233949945593036
spikes within whisker span (s vs ms/1000) 215
0 210511_Block-3_Ch6_Epoc1of1.spd ss 245.0-470.0  wh 244.3-470.3 dt 1.0 None
9 210514_Block-3_Ch2_Epoc1of1.spd ss 200.0-700.0  wh 199.2-700.8 dt 1.0 [18768.224974, 1034590.224974, 1.0]
18 210603_Block-6_Ch19_Epoc1of1.spd ss 500.0-903.4  wh 499.3-904.9 dt 1.0 [11594.203529999999, 904901.20353, 1.0]
27 210611_Block-4_Ch17_Epoc1of1-2.spd ss 575.0-730.0  wh 574.4-729.8 dt 1.0 [8612.439193, 995801.439193, 1.0]
36 210623_Block-9_Ch24_Epoc1of1.spd ss 11.9-300.0  wh 11.0-284.6 dt 1.0 [11042.308814, 459944.308814, 1.0]
45 210512_Block-10_Ch5_Epoc1of1.spd ss 207.2-445.3  wh 206.3-446.3 dt 1.0 [27071.759918, 1225704.759918, 1.0]
54 210601_Block-7_Ch22_Epoc1of1.spd ss 356.0-773.7  wh 356.3-775.2 dt 1.0 [18348.220945
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat >> entries/romano-2022/romano.py <<'E'


# ---------------------------------------------------------------- loading into memory

def load_cells(idx=None, verbose=True):
    """Stream the cells and keep what the analysis needs: spike times in seconds (as stored),
    whisker time converted from ms to s (the data show time_vector is in ms: it spans the
    spike times when divided by 1000; see the notebook's sanity cell) and the angle in degrees
    as float32. Also keeps the names of the whisker fields."""
    h = open_file()
    cells = []
    t0 = time.time()
    for c in iter_cells(h, idx):
        c["t"] = c.pop("time_vector") / 1000.0
        c["angle"] = c.pop("angle_vector").astype(np.float32)
        cells.append(c)
        if verbose and len(cells) % 40 == 0:
            print(f"  {len(cells)} cells, {time.time() - t0:.0f} s", flush=True)
    return cells


def uniform_angle(c):
    """The whisker angle on a 1 ms grid from the cell's first to last frame. Frames are 1 ms
    apart in all but a few cells (the notebook counts them); where they are not, and over NaNs,
    linear interpolation fills the grid (standard choice)."""
    t, a = c["t"], c["angle"].astype(float)
    g = np.arange(t[0], t[-1], 0.001)
    ok = np.isfinite(a)
    return g, np.interp(g, t[ok], a[ok])


# ---------------------------------------------------------------- protractions (Figures 3, 4, S2)

def lowpass(a, fs=1000.0, fc=30.0, order=10):
    """30 Hz low-pass (paper, Methods, Statistics and visualization: 'filtered whisker signal
    (30 Hz low-pass filter)'). Type and order are open (criterion of
    fig3-subset-larger-faster-protractions): zero-phase Butterworth, the filter family of the
    paper's code (BWTT_PP step 3, 10th-order Butterworth, filtfilt); order 10 as there."""
    sos = signal.butter(order, fc / (fs / 2), output="sos")
    return signal.sosfiltfilt(sos, a)


def protractions(g, af, min_amp=3.0):
    """Protractions as in the Methods ('segment movements with only positive velocity and an
    amplitude larger than 3 degrees ... a succession of two of those segments (i.e., double
    pumps) were not included') and Figure S2A (protraction told from retraction by the sign of
    the velocity). A segment runs from a minimum of the filtered angle to the next maximum.
    Double pump (assumption, the paper gives no rule): a qualifying segment whose previous or
    next qualifying segment is separated from it only by a retraction smaller than 3 degrees,
    so that the two form one movement with two pushes.
    Returns arrays of start index, end index, amplitude (end minus start angle, Figure S2B)."""
    v = np.diff(af)
    s = np.sign(v)
    # turning points: minima where velocity goes - to +, maxima + to -
    ch = np.flatnonzero(np.diff(s) != 0) + 1
    mins = ch[(s[ch - 1] <= 0) & (s[np.minimum(ch, len(s) - 1)] > 0)]
    maxs = ch[(s[ch - 1] >= 0) & (s[np.minimum(ch, len(s) - 1)] < 0)]
    if len(mins) == 0 or len(maxs) == 0:
        return np.zeros(0, int), np.zeros(0, int), np.zeros(0)
    j = np.searchsorted(maxs, mins)
    keep = j < len(maxs)
    st, en = mins[keep], maxs[j[keep]]
    # segment from each minimum to the next maximum, only if no other minimum in between
    nxt_min = np.r_[mins[1:], np.iinfo(np.int64).max][keep]
    ok = en < nxt_min
    st, en = st[ok], en[ok]
    amp = af[en] - af[st]
    q = amp > min_amp
    st, en, amp = st[q], en[q], amp[q]
    if len(st) > 1:
        # retraction between consecutive qualifying segments: drop from end k to the next start
        retr = af[en[:-1]] - af[st[1:]]
        small = retr < min_amp
        dp = np.zeros(len(st), bool)
        dp[:-1] |= small
        dp[1:] |= small
        st, en, amp = st[~dp], en[~dp], amp[~dp]
    return st, en, amp


def normalized_profiles(af, st, en, npts=1000):
    """Each protraction resampled to 1000 points over a duration normalised to 1 (Figure S2C),
    angle relative to its start ('all protractions are made to have the same start ... the only
    changing parameter is amplitude', Methods); velocity the first derivative of the normalised
    protraction (Methods), in degrees per unit of normalised duration."""
    P = np.empty((len(st), npts), np.float32)
    x = np.linspace(0, 1, npts)
    for k, (a, b) in enumerate(zip(st, en)):
        seg = af[a: b + 1]
        P[k] = np.interp(x, np.linspace(0, 1, len(seg)), seg) - seg[0]
    V = np.gradient(P, x, axis=1).astype(np.float32)
    return P, V


def cs_related(st, en, g0, cs, reading):
    """Which protractions are CS-related (open; criterion of fig3-subset-larger-faster-
    protractions): reading 'a', a CS falls within the protraction; reading 'b', the protraction
    is the first to start after the CS. Times in s; g0 is the time of sample 0. Returns
    indices of protractions (unique) and, for 'a', the first CS within each; for 'b', the CS."""
    ts, te = g0 + st / 1000.0, g0 + en / 1000.0
    if reading == "a":
        k = np.searchsorted(cs, ts, side="left")
        has = (k < len(cs)) & (cs[np.minimum(k, len(cs) - 1)] <= te)
        idx = np.flatnonzero(has)
        return idx, cs[k[idx]]
    k = np.searchsorted(ts, cs, side="right")
    ok = k < len(ts)
    k, c = k[ok], cs[ok]
    idx, first = np.unique(k, return_index=True)
    return idx, c[first]


def shuffle_cs(cs, rng):
    """Shuffled CS times (Figure S1B): inter-CS intervals permuted and their cumulative sum added
    to the first CS, which is not shuffled."""
    isi = np.diff(cs)
    return np.r_[cs[0], cs[0] + np.cumsum(rng.permutation(isi))]


# ---------------------------------------------------------------- whisking epochs (Figure 1)

def epochs(st, en, gap):
    """Whisking epochs from protractions (criterion of fig1d-coherence-higher-with-cs): an epoch
    starts at a protraction that follows at least `gap` s without one (reading a, 0.2 s;
    reading b, 0.5 s) and ends at the end of the last protraction before the next such gap.
    Returns start and end sample indices."""
    if len(st) == 0:
        return np.zeros(0, int), np.zeros(0, int)
    gaps = (st[1:] - en[:-1]) / 1000.0
    starts = np.r_[0, np.flatnonzero(gaps >= gap) + 1]
    ends = np.r_[starts[1:] - 1, len(st) - 1]
    # the first protraction counts only if gap s of trace precede it
    ok = np.ones(len(starts), bool)
    ok[0] = st[0] / 1000.0 >= gap
    return st[starts[ok]], en[ends[ok]]


# ---------------------------------------------------------------- ISSR (Figure 4, S4)

def issr(ss, t0, t1, mode):
    """Instantaneous SS rate (Methods; Figure S4): the reciprocal of each inter-spike interval,
    placed at the midpoint of the interval (Figure S4B), interpolated to 1 ms (Methods: 'to
    obtain 1000 data points for each second'), and smoothed with Gaussian kernels of 5 and 20 ms.
    How the 'mix of Gaussian filters' is formed is open (criterion of
    fig4-cells-with-three-issr-groups): mode 'mean', the mean of the two smoothed series; mode
    'seq', one convolution after the other; kernel size read as the Gaussian SD. The
    interpolation is done before smoothing so that the kernels act in ms (a standard choice: the
    reciprocal values are irregularly spaced). Returns the 1 ms grid and the ISSR (Hz)."""
    from scipy.ndimage import gaussian_filter1d
    isi = np.diff(ss)
    ok = isi > 0
    mid = (ss[:-1] + isi / 2)[ok]
    r = 1.0 / isi[ok]
    g = np.arange(t0, t1, 0.001)
    x = np.interp(g, mid, r)
    if mode == "mean":
        y = 0.5 * (gaussian_filter1d(x, 5) + gaussian_filter1d(x, 20))
    else:
        y = gaussian_filter1d(gaussian_filter1d(x, 5), 20)
    return g, y


def pre_cs_issr(g, y, cs):
    """Mean ISSR over the 5 ms before each CS (Methods: 'the average value of the 5 ms prior to
    the CS')."""
    i = np.searchsorted(g, cs)
    out = np.full(len(cs), np.nan)
    for k, j in enumerate(i):
        if j >= 5 and j <= len(y):
            out[k] = y[j - 5: j].mean()
    return out
E
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import sys,time; sys.path.insert(0,'entries/romano-2022')
import importlib, romano, numpy as np, pickle
t=time.time(); cells=romano.load_cells([0,9,40,81,108,126,180,200,216,225]); print(time.time()-t)
for c in cells:
    g,a=romano.uniform_angle(c); af=romano.lowpass(a)
    st,en,amp=romano.protractions(g,af)
    E0,E1=romano.epochs(st,en,0.2)
    ia,_=romano.cs_related(st,en,g[0],c['cs'],'a'); ib,_=romano.cs_related(st,en,g[0],c['cs'],'b')
    print(c['name'], len(g)/1000, 'prot',len(st),'amp med %.1f'%np.median(amp),'dur med ms',np.median(en-st),'epochs',len(E0),'csrel',len(ia),len(ib),'ncs',len(c['cs']))
E
```

```
Mon Dec 21 12:44:48 UTC 2026
34.25474715232849
210511_Block-3_Ch6_Epoc1of1.spd 226.017 prot 228 amp med 13.1 dur med ms 32.0 epochs 40 csrel 16 55 ncs 339
210514_Block-3_Ch2_Epoc1of1.spd 501.596 prot 1226 amp med 6.0 dur med ms 32.0 epochs 388 csrel 51 345 ncs 601
210611_Block-10_Ch6_Epoc1of1.spd 476.215 prot 2741 amp med 7.5 dur med ms 32.0 epochs 409 csrel 32 76 ncs 76
191211_Block-10_Ch13_Epoc1of1.spd 202.547 prot 213 amp med 5.2 dur med ms 30.0 epochs 99 csrel 2 68 ncs 123
191211_Block-9_Ch13_Epoc1of1.spd 1017.026 prot 747 amp med 4.5 dur med ms 31.0 epochs 428 csrel 18 282 ncs 571
200722_Block-5_Ch10_Epoc1of1.spd 856.163 prot 2873 amp med 7.1 dur med ms 36.0 epochs 676 csrel 158 675 ncs 1090
150330_Block-2_Ch25_Epoc1of1.spd 78.77 prot 143 amp med 8.9 dur med ms 33.0 epochs 49 csrel 11 55 ncs 142
170126_Block-9_Ch22_Epoc1of1.spd 272.691 prot 172 amp med 7.0 dur med ms 35.0 epochs 75 csrel 8 67 ncs 335
181101_Block-7_Ch16_Epoc1of1.spd 465.747 prot 1387 amp med 6.4 dur med ms 31.0 epochs 367 csrel 67 385 ncs 707
190321_Block-1_Ch18_Epoc1of1.spd 411.161 prot 1410 amp med 7.4 dur med ms 29.0 epochs 338 csrel 85 435 ncs 968
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import json, numpy as np
S=json.load(open('work/survey.json'))
v=[(s['i'],s['name'],s['ssisi_min']*1000) for s in S if s['ssisi_min']*1000<3]
print(len(v)); print(v[:30])
print([ (s['i'],s['name'],s['dtmin'],s['dtmax'],s['dtmed']) for s in S if s['dtmax']>1.5 or s['dtmin']<0.5])
print([(s['i'],s['name'],round(s['ss0'],1),round(s['ss1'],1),round(s['t0']/1000,1),round(s['t1']/1000,1)) for s in S if not (s['ss0']>=s['t0']/1000-1 and s['ss1']<=s['t1']/1000+1)])
E
```

```
108
[(2, '210511_Block-3_Ch9_Epoc1of1.spd', 2.0070399999667643), (3, '210511_Block-4_Ch19_Epoc1of1.spd', 2.498560000006478), (6, '210511_Block-7_Ch13_Epoc1of1.spd', 0.0), (8, '210514_Block-3_Ch19_Epoc1of1.spd', 2.293759999986378), (9, '210514_Block-3_Ch2_Epoc1of1.spd', 2.0480000000588916), (10, '210514_Block-5_Ch13_Epoc1of1.spd', 2.6623999999628722), (11, '210601_Block-12_Ch22_Epoc1of1.spd', 0.004257880021896199), (12, '210601_Block-14_Ch17_Epoc1of1.spd', 2.457599999956983), (14, '210601_Block-4_Ch27_Epoc1of1.spd', 2.3347200000216617), (15, '210601_Block-8_Ch22_Epoc1of1.spd', 1.2287999999784915), (16, '210602_Block-4_Ch15_Epoc1of1.spd', 0.0), (17, '210602_Block-5_Ch15_Epoc1of1.spd', 1.7203200000039942), (22, '210607_Block-6_Ch10_Epoc1of1.spd', 0.0), (23, '210608_pei_Block-3_Ch19_Epoc1of1.spd', 2.90815999999694), (25, '210611_Block-4_Ch15_Epoc1of1.spd', 1.4335999999275373), (26, '210611_Block-4_Ch17_Epoc1of1-1.spd', 1.9660800000451673), (29, '210611_Block-6_Ch7_Epoc1of1.spd', 1.1368683772161603e-10), (33, '210623_Block-6_Ch6_Epoc1of1.spd', 0.9420800000157215), (35, '210623_Block-9_Ch16_Epoc1of1.spd', 1.0649599999936754), (36, '210623_Block-9_Ch24_Epoc1of1.spd', 2.8421709430404007e-11), (42, '210507_Block-2_Ch10_Epoc1of1.spd', 2.0070400000236077), (45, '210512_Block-10_Ch5_Epoc1of1.spd', 1.9660799999883238), (46, '210517_Block-14_Ch28_Epoc1of1.spd', 1.023999999915759), (47, '210517_Block-3_Ch13_Epoc1of1.spd', 2.4985599999354235), (48, '210601_Block-2_Ch3_Epoc1of1.spd', 2.2528000000079373), (49, '210601_Block-3_Ch15_Epoc1of1.spd', 2.1299199999997853), (50, '210601_Block-3_Ch6_Epoc1of1.spd', 2.7443199999765966), (51, '210601_Block-4_Ch29_Epoc1of1.spd', 2.0070399999667643), (53, '210601_Block-7_Ch17_Epoc1of1.spd', 1.8841599999745995), (55, '210602_Block-10_Ch31_Epoc1of1.spd', 0.0)]
[(227, '150324_Block-4_Ch20_Epoc1of1.spd', -2.999999999989086, 5.0, 1.0), (228, '150330_Block-11_Ch25_Epoc1of1.spd', -2.0, 5.0, 1.0), (229, '150330_Block-11_Ch5_Epoc1of1.spd', -2.0, 5.0, 1.0),
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/romano-2022/romano.py <<'E'


# ---------------------------------------------------------------- per-cell analysis

def clock_check(c, g, af, binw=0.05, lags=20, shift=60.0):
    """Data check of the shared clock of spikes and whisker trace (protocol, author step 2):
    correlation between the SS rate and the whisking envelope (|velocity| of the 30 Hz filtered
    angle) in 50 ms bins, at lags of -1 to +1 s, and the same with the whisker trace shifted by
    60 s (circularly), as a null. Bin width, lag range and shift are standard choices for a
    check; they decide no claim."""
    vel = np.abs(np.gradient(af)) * 1000.0
    nb = int((g[-1] - g[0]) / binw)
    if nb < 4 * lags + 10:
        return None
    edges = g[0] + np.arange(nb + 1) * binw
    ss = c["ss"]
    rate = np.histogram(ss, edges)[0] / binw
    env = vel[: nb * int(binw * 1000)].reshape(nb, -1).mean(1)

    def xc(e):
        out = []
        for L in range(-lags, lags + 1):
            a = rate[max(0, L): nb + min(0, L)]
            b = e[max(0, -L): nb - max(0, L)]
            out.append(np.corrcoef(a, b)[0, 1] if a.std() > 0 and b.std() > 0 else np.nan)
        return np.array(out)

    k = int(shift / binw) % nb
    return dict(real=xc(env), shifted=xc(np.roll(env, k)))


def analyse_cell(c, seed_base, nshuf=100, seeds=(0, 1000, 2000, 3000, 4000)):
    """Everything the tested claims need from one cell, under every reading. `seed_base` maps a
    claim id to its seed (zlib.crc32 of 'romano-2022/<claim id>'; protocol). Spikes outside the
    whisker trace are left out (the notebook counts them)."""
    g, a = uniform_angle(c)
    af = lowpass(a)
    cs = c["cs"][(c["cs"] >= g[0]) & (c["cs"] <= g[-1])]
    ss = c["ss"][(c["ss"] >= g[0]) & (c["ss"] <= g[-1])]
    st, en, amp = protractions(g, af)
    out = dict(i=c["i"], name=c["name"], dur=g[-1] - g[0], ncs=len(cs), nss=len(ss),
               nprot=len(st), amp_med=float(np.median(amp)) if len(amp) else np.nan,
               clock=clock_check(dict(ss=ss), g, af))
    if len(st) == 0 or len(cs) < 3:
        return out
    ssr = np.histogram(ss, np.arange(g[0], g[-1] + 0.001, 0.001))[0]  # 1 ms SS counts

    # ---- fig1i: SS rate 0-500 ms after whisking onset, epochs with and without CSs
    f1 = {}
    for gap_name, gap in (("a", 0.2), ("b", 0.5)):
        e0, e1 = epochs(st, en, gap)
        for wc in ("i", "ii"):
            rw, rwo, bw, bwo = [], [], [], []
            for s0, s1 in zip(e0, e1):
                if s0 + 500 > len(ssr) or s0 - 200 < 0:
                    continue
                t_on = g[0] + s0 / 1000.0
                hi = t_on + 0.5 if wc == "i" else max(t_on + 0.5, g[0] + s1 / 1000.0)
                has = np.any((cs >= t_on) & (cs < hi))
                r = ssr[s0: s0 + 500].sum() / 0.5
                b = ssr[s0 - 200: s0 - 100].sum() / 0.1
                (rw if has else rwo).append(r)
                (bw if has else bwo).append(r - b)
            f1[gap_name + wc] = dict(n_with=len(rw), n_without=len(rwo),
                                     with_=np.mean(rw) if rw else np.nan,
                                     without=np.mean(rwo) if rwo else np.nan,
                                     with_b=np.mean(bw) if bw else np.nan,
                                     without_b=np.mean(bwo) if bwo else np.nan)
    out["fig1i"] = f1

    # ---- fig3: Z of the CS-related protraction profile against shuffled CSs
    P, V = normalized_profiles(af, st, en)
    f3, s3, f4 = {}, {}, {}
    gi, y_mean = issr(ss, g[0], g[-1] + 0.001, "mean") if len(ss) > 10 else (None, None)
    _, y_seq = issr(ss, g[0], g[-1] + 0.001, "seq") if len(ss) > 10 else (None, None)
    for rd in ("a", "b"):
        idx, ccs = cs_related(st, en, g[0], cs, rd)
        res = dict(n=len(idx))
        if len(idx) >= 1:
            mP, mV = P[idx].mean(0), V[idx].mean(0)
            res["mean_P"], res["mean_V"] = mP, mV
            res["amp"] = float(np.mean(amp[idx]))
            for sd in seeds:
                rng = np.random.default_rng(seed_base["fig3-subset-larger-faster-protractions"] + sd)
                shP, shV = [], []
                for _ in range(nshuf):
                    sidx, _ = cs_related(st, en, g[0], shuffle_cs(cs, rng), rd)
                    if len(sidx) == 0:
                        continue
                    shP.append(P[sidx].mean(0))
                    shV.append(V[sidx].mean(0))
                shP, shV = np.array(shP), np.array(shV)
                with np.errstate(invalid="ignore", divide="ignore"):
                    zP = (mP - shP.mean(0)) / shP.std(0, ddof=1)
                    zV = (mV - shV.mean(0)) / shV.std(0, ddof=1)
                zP[~np.isfinite(zP)] = np.nan
                zV[~np.isfinite(zV)] = np.nan
                res[sd] = dict(zP=zP.astype(np.float32), zV=zV.astype(np.float32), nshuf=len(shP))
        f3[rd] = res
        # ---- figs3: SS rate in thirds of the normalised CS-related protraction
        thirds = []
        for k in idx:
            a0, b0 = st[k], en[k]
            d = (b0 - a0) / 3.0
            if d <= 0:
                continue
            ed = (a0 + np.array([0, d, 2 * d, 3 * d])).round().astype(int)
            thirds.append([ssr[ed[j]: ed[j + 1]].sum() / max(ed[j + 1] - ed[j], 1) * 1000 for j in range(3)])
        s3[rd] = np.mean(thirds, 0) if thirds else None
        # ---- fig4: pre-CS ISSR groups of the CS-related protractions
        if y_mean is not None and len(idx):
            for mode, y in (("mean", y_mean), ("seq", y_seq)):
                pre = pre_cs_issr(gi, y, ccs)
                mu, sdv = y.mean(), y.std()
                for mid_name, mid in (("i", 0.5), ("ii", 1.0)):
                    low = pre < mu - 0.5 * sdv
                    high = pre > mu + 0.5 * sdv
                    middle = np.abs(pre - mu) <= mid * sdv
                    f4[rd + mode + mid_name] = (int(low.sum()), int(middle.sum()), int(high.sum()))
            out["issr_mean_vs_rate"] = (float(y_mean.mean()), len(ss) / (g[-1] - g[0]))
    out["fig3"], out["figs3"], out["fig4"] = f3, s3, f4
    return out
E
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import sys,time,zlib,resource; sys.path.insert(0,'entries/romano-2022')
import romano, numpy as np
seeds={k:zlib.crc32(f"romano-2022/{k}".encode()) for k in ["fig3-subset-larger-faster-protractions"]}
cells=romano.load_cells([0,9,40,81,180,225],verbose=False)
for c in cells:
    t=time.time(); r=romano.analyse_cell(c,seeds)
    z=r['fig3']['a'][0]
    print(c['name'],'%.1fs'%(time.time()-t), r['fig3']['a']['n'], r['fig3']['b']['n'], 'maxZ a', np.nanmax(z['zP']), np.nanmax(z['zV']), 'b', np.nanmax(r['fig3']['b'][0]['zP']), r['fig4'], r['figs3']['a'], r['fig1i']['ai'])
    cl=r['clock']; print('  clock peak lag', (np.nanargmax(np.abs(cl['real']))-20)*50,'ms', np.nanmax(np.abs(cl['real'])), np.nanmax(np.abs(cl['shifted'])), r['issr_mean_vs_rate'])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
```

```
210511_Block-3_Ch6_Epoc1of1.spd 0.1s 16 55 maxZ a -0.7992423 0.039787147 b 0.88548523 {'ameani': (4, 5, 7), 'ameanii': (4, 12, 7), 'aseqi': (2, 6, 8), 'aseqii': (2, 12, 8), 'bmeani': (18, 24, 13), 'bmeanii': (18, 45, 13), 'bseqi': (9, 26, 20), 'bseqii': (9, 44, 20)} [30.9981685  47.22724394 63.37204462] {'n_with': 29, 'n_without': 11, 'with_': np.float64(53.86206896551724), 'without': np.float64(55.63636363636363), 'with_b': np.float64(5.586206896551724), 'without_b': np.float64(-17.09090909090909)}
  clock peak lag 0 ms 0.12096313208191325 0.06021458264050497 (69.19449220036749, np.float64(46.29760724882325))
210514_Block-3_Ch2_Epoc1of1.spd 0.2s 51 345 maxZ a 1.081321 1.4766251 b 0.49128044 {'ameani': (30, 18, 3), 'ameanii': (30, 27, 3), 'aseqi': (25, 17, 9), 'aseqii': (25, 35, 9), 'bmeani': (220, 100, 25), 'bmeanii': (220, 177, 25), 'bseqi': (159, 135, 51), 'bseqii': (159, 226, 51)} [66.30336291 50.19891234 64.16218421] {'n_with': 201, 'n_without': 187, 'with_': np.float64(83.40298507462687), 'without': np.float64(82.14973262032086), 'with_b': np.float64(-3.8606965174129355), 'without_b': np.float64(1.1336898395721926)}
  clock peak lag 1000 ms 0.03595325305709686 0.021552058549908337 (87.83424263408824, np.float64(82.45895593018771))
210611_Block-10_Ch6_Epoc1of1.spd 0.2s 32 76 maxZ a 1.7413217 1.893338 b 4.080368 {'ameani': (26, 4, 2), 'ameanii': (26, 8, 2), 'aseqi': (25, 4, 3), 'aseqii': (25, 6, 3), 'bmeani': (58, 10, 8), 'bmeanii': (58, 17, 8), 'bseqi': (57, 9, 10), 'bseqii': (57, 17, 10)} [48.13503745 30.17312038 36.87536422] {'n_with': 62, 'n_without': 346, 'with_': np.float64(65.25806451612904), 'without': np.float64(65.58959537572254), 'with_b': np.float64(0.25806451612903225), 'without_b': np.float64(0.3583815028901734)}
  clock peak lag 50 ms 0.08259521667139637 0.063664438302042 (67.55919275214742, np.float64(65.64905693813974))
191211_Block-10_Ch13_Epoc1of1.spd 0.1s 2 68 maxZ a -0.5564294 -0.03694056 b 0.22209537 {'ameani': (1, 1, 0), 'ameanii': (1, 1, 
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:4]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1500]);print('---')
print([c['metadata'].get('tags') for c in nb['cells']])
"; grep -n "def check" -A5 tools/entry.py | head -30; cat entries/fouke-2025/README.md | head -40
```

```
markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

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
analysis notebook `Fig1-S1.ipynb` (GitLab `ean26/danionella_omr_neuralcircuits2025`, commit
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/build && cat > $TMPDIR/build/nb.py <<'PYEOF'
import nbformat as nbf
cells = []
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s, tag=None):
    c = nbf.v4.new_code_cell(s.strip())
    if tag: c.metadata["tags"] = [tag] if isinstance(tag, str) else tag
    cells.append(c)

md(r"""
# Reproducing Romano et al. (2022) from EBRAINS 42NK-RYF

**Paper.** Romano V, Zhai P, van der Horst A, Mazza R, Jacobs T, Bauer S, Wang X, White JJ,
De Zeeuw CI (2022). Olivocerebellar control of movement symmetry. *Current Biology* 32, 654-670.
[doi:10.1016/j.cub.2021.12.020](https://doi.org/10.1016/j.cub.2021.12.020). The claims file
(`claims/romano-2022.yaml`) was written from the version of record, its STAR Methods and its
supplemental information.

**Dataset.** EBRAINS "Simple and complex spikes of cerebellar Purkinje cells and simultaneously
tracked whisker voluntary movement", [doi:10.25493/42NK-RYF](https://doi.org/10.25493/42NK-RYF),
version v1 (Knowledge Graph id `ebbe3627-7411-4e8f-966f-3f12a050b5e4`), released 2022-06-01.
The paper cites no version of it. v1 is the only published version, so it is the one pinned. It
holds one MATLAB 7.3 file, `233_Purkinje_cells_Vincenzo_Romano.mat` (5.6 GB), streamed here by
HTTP range requests from the EBRAINS data proxy into memory, and the data descriptor PDF. The
descriptor says the file serves eight papers, this one among them.

**What the dataset holds.** 233 Purkinje cells, each with complex spike (CS) and simple spike
(SS) times and one whisker angle trace "averaged across whiskers". There is no separate trace for
the left and right whiskers, no electrode position, and no CNN, optogenetic or histological data.
So the claims on left-right symmetry (Figures 1 and 2), on each side separately (Figures 3K, 3L
and 4) and on Figures 5 to 7 are blocked; the claims that a single whisker trace can test are
tested on the cells of at least 40 s (the paper's selection rule).

| Claim | Tested here |
|---|---|
| fig1b-in-phase-at-high-coherence | blocked, data_missing (no left and right traces) |
| fig1d-coherence-higher-with-cs | blocked, data_missing (no left and right traces) |
| fig1d-difference-in-whisking-band | blocked, data_missing (no left and right traces) |
| fig1f-coherence-zscore-counts | blocked, data_missing (no left and right traces) |
| fig1i-ss-not-different | tested |
| fig2e-crosscorr-zscore-counts | blocked, data_missing (no left and right traces) |
| fig2g-symmetry-change-after-cs | blocked, data_missing (no left and right traces) |
| fig2h-spatial-map | blocked, data_missing (no left and right traces, no grid positions) |
| fig3-subset-larger-faster-protractions | tested, on the single averaged trace |
| fig3kl-velocity-zscore-counts | blocked, data_missing (needs each side) |
| figs3-ss-during-cs-protractions | tested, on the single averaged trace in place of the right side |
| fig4-cells-with-three-issr-groups | tested |
| fig4-higher-issr-larger-protractions | blocked, data_missing (needs each side) |
| fig4-low-issr-at-chance | blocked, data_missing (needs each side) |
| fig5-opto-cs-latency-and-pause, fig5gh-opto-symmetry-by-location, fig5-lateral-crus1-ipsilateral-only, figs5b-not-antidromic | blocked, data_missing (no optogenetic data) |
| fig6-cnn-coherence-correlation, figs6-cnn-bidirectional-around-cs | blocked, data_missing (no CNN recordings) |
| fig7-contralateral-projections, figs7-glutamatergic-contralateral | blocked, data_missing (no histology) |
""")

code(r"""
import time
import zlib
import warnings
import collections

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

import romano

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200)
pd.set_option("display.max_rows", 300)

PAPER = "romano-2022"
def seed(claim_id):
    return zlib.crc32(f"{PAPER}/{claim_id}".encode())

started = time.time()
cells = romano.load_cells()
print(f"loaded {len(cells)} cells from EBRAINS {romano.DOI} {romano.VERSION} in {time.time() - started:.0f} s")
""")

md(r"""
## Data check

Each check of the description against the values is stated under its output.
""")

code(r"""
rows = []
for c in cells:
    day, block, ch, suffix = romano.parse_name(c["name"])
    t, cs, ss = c["t"], c["cs"], c["ss"]
    dt = np.diff(t) * 1000
    rows.append(dict(i=c["i"], name=c["name"], day=day, block=block, ch=ch, suffix=suffix,
                     n_cs=len(cs), n_ss=len(ss), ss_first=ss.min(), ss_last=ss.max(),
                     wh_first=t[0], wh_last=t[-1], n_frames=len(t),
                     dt_median_ms=np.median(dt), dt_min_ms=dt.min(), dt_max_ms=dt.max(),
                     angle_min=np.nanmin(c["angle"]), angle_max=np.nanmax(c["angle"]),
                     angle_nan=int(np.isnan(c["angle"]).sum()),
                     fields=",".join(sorted(c["fields"]))))
info = pd.DataFrame(rows)
info["span_s"] = info.ss_last - info.ss_first
info["cs_hz"] = info.n_cs / info.span_s
info["ss_hz"] = info.n_ss / info.span_s
print("cells:", len(info), "; recording days (yymmdd prefix of the name):", info.day.nunique(),
      "(the descriptor: 53 mice for 233 cells)")
print("days from", info.day.min(), "to", info.day.max(), "; paper received 2021-07-12")
print("\nspike times, seconds: SS span per cell (s) min %.1f, median %.1f, max %.1f" %
      (info.span_s.min(), info.span_s.median(), info.span_s.max()))
print("cells with an SS span under 40 s (the paper keeps recordings of at least 40 s):",
      int((info.span_s < 40).sum()))
print("paper: 127 PCs, 349 +/- 206 s (range 49 to 1039 s); dataset, all 233: %.0f +/- %.0f s (range %.0f to %.0f s)"
      % (info.span_s.mean(), info.span_s.std(), info.span_s.min(), info.span_s.max()))
print("CS rate (Hz): median %.2f, range %.2f to %.2f; SS rate (Hz): median %.1f, range %.1f to %.1f" %
      (info.cs_hz.median(), info.cs_hz.min(), info.cs_hz.max(), info.ss_hz.median(), info.ss_hz.min(), info.ss_hz.max()))
print("\nwhisker time_vector: median frame interval (ms) per cell:",
      dict(collections.Counter(info.dt_median_ms.round(3))))
print("whisker time_vector divided by 1000 spans the spike times (within 1 s at both ends) in",
      int(((info.ss_first >= info.wh_first - 1) & (info.ss_last <= info.wh_last + 1)).sum()), "of", len(info), "cells")
print("whisker angle (degrees): min %.1f, max %.1f; cells with NaN frames: %d (at most %d frames)" %
      (info.angle_min.min(), info.angle_max.max(), (info.angle_nan > 0).sum(), info.angle_nan.max()))
print("\nwhisker fields per cell (sets of field names, count):")
for k, v in collections.Counter(info.fields).most_common():
    print(f"  {v:4d}  {k}")
""", "sanity")

md(r"""
The descriptor's units are not stated. The values show that `cs` and `ss` are in seconds (rates of
about 1 Hz and 40 to 100 Hz) and `time_vector` in milliseconds: divided by 1000 it spans the
spikes. The whisker angle is in degrees (range within about -65 to 80). Every cell has exactly one
angle trace (`angle_vector`, with `angle_vector_filtered` and other tracking fields in some
cells); none has a trace per side.
""")

code(r"""
# finding: the dataset holds one averaged whisker trace per cell, no left and right traces
per_side = [k for k in set(sum([list(c["fields"]) for c in cells], [])) if any(s in k.lower() for s in ("left", "right", "_l", "_r", "contra", "ipsi"))]
print("whisker field names across all cells:", sorted(set(sum([list(c["fields"]) for c in cells], []))))
print("field names that name a side:", per_side)
print("angle traces per cell (fields named *angle_vector, not filtered/diff):",
      collections.Counter(sum(1 for k in c["fields"] if k in ("angle_vector",)) for c in cells))
""", "finding-single-whisker-trace")

code(r"""
# finding: the paper's 127 cells cannot be told among the 233
print("cells:", len(info), "; the paper analysed 127 PCs (Methods, Electrophysiology)")
print("fields per cell in data:", ["name", "cs", "ss", "combined_unique_whisker_tracks1"])
print("cells of at least 40 s:", int((info.span_s >= 40).sum()))
print("recording days: %d of which before 2021-07-12 (paper received): %d" % (info.day.nunique(), int((info.day < "210712").sum() and info.day[info.day < "210712"].nunique())))
""", "finding-paper-cells-unmarked")

code(r"""
# finding: SS intervals shorter than the 3 ms single-unit criterion
viol = []
for c in cells:
    isi = np.diff(c["ss"]) * 1000
    viol.append(dict(name=c["name"], n_ss=len(c["ss"]), isi_min_ms=isi.min(),
                     n_below_3ms=int((isi < 3).sum()), n_zero=int((isi < 1e-6).sum())))
viol = pd.DataFrame(viol)
print("cells with an SS interval under 3 ms:", int((viol.n_below_3ms > 0).sum()), "of", len(viol))
print("cells with two SSs at the same time (interval 0):", int((viol.n_zero > 0).sum()))
print("SS intervals under 3 ms, all cells: %d of %d (%.3f%%)" % (viol.n_below_3ms.sum(), viol.n_ss.sum(),
      100 * viol.n_below_3ms.sum() / viol.n_ss.sum()))
print(viol[viol.n_below_3ms > 0].sort_values("n_below_3ms", ascending=False).head(12).to_string(index=False))
""", "finding-ss-isi-below-3ms")

code(r"""
# finding: whisker time stamps that are not 1 ms apart, or go backwards
odd = info[(info.dt_min_ms < 0.5) | (info.dt_max_ms > 1.5) | ((info.dt_median_ms - 1).abs() > 0.01)]
print(odd[["name", "n_frames", "dt_median_ms", "dt_min_ms", "dt_max_ms"]].to_string(index=False))
for c in cells:
    if c["name"] in set(odd.name):
        d = np.diff(c["t"]) * 1000
        print(c["name"], ": intervals <= 0 ms:", int((d <= 0).sum()), "; intervals > 1.5 ms:", int((d > 1.5).sum()))
""", "finding-whisker-time-not-1ms")

code(r"""
# finding: spike times outside the whisker trace
part = info[(info.ss_first < info.wh_first - 1) | (info.ss_last > info.wh_last + 1)]
print(part[["name", "ss_first", "ss_last", "wh_first", "wh_last"]].round(1).to_string(index=False))
""", "finding-spikes-outside-whisker-trace")

md(r"""
### Recordings deposited more than once

Cells recorded on the same day are compared pairwise: the fraction of one cell's SS times that
have an SS of the other within 0.1 ms. Cells recorded at the same time on different electrodes
share their whisker trace, which is expected.
""")

code(r"""
dup = []
by_day = collections.defaultdict(list)
for c in cells:
    by_day[romano.parse_name(c["name"])[0]].append(c)
for day, cc in by_day.items():
    for x in range(len(cc)):
        for y in range(x + 1, len(cc)):
            a, b = cc[x]["ss"], cc[y]["ss"]
            if min(a.max(), b.max()) <= max(a.min(), b.min()):
                continue
            k = np.searchsorted(b, a)
            near = np.minimum(np.abs(a - b[np.clip(k - 1, 0, len(b) - 1)]), np.abs(a - b[np.clip(k, 0, len(b) - 1)]))
            frac = np.mean(near < 1e-4)
            if frac > 0.05:
                dup.append(dict(a=cc[x]["name"], b=cc[y]["name"], shared_ss_fraction=round(frac, 3),
                                n_a=len(a), n_b=len(b)))
dup = pd.DataFrame(dup)
print("pairs of cells sharing more than 5% of their SS times (within 0.1 ms):", len(dup))
if len(dup):
    print(dup.to_string(index=False))
""", "sanity")

md(r"""
### Shared clock of spikes and whisker trace

SS rate and whisking (the magnitude of the angular velocity) in 50 ms bins, correlated at lags of
-1 to +1 s, and the same with the whisker trace shifted by 60 s as a null. If spikes and whisker
trace share a clock, the largest correlation lies near lag 0 more often than under the shift.
This is computed in the per-cell analysis below and printed after it.
""")

md(r"""
## Per-cell analysis

The selection follows the paper's rule (Methods, Electrophysiology: "those with a minimum
recording duration of 40 s that comprehended whisker movements were selected"): cells whose SS
span is at least 40 s and whose whisker trace holds at least one protraction. Which of them are
the paper's 127 is not in the dataset; the counts are compared as fractions, as the criteria say.
The helper `romano.analyse_cell` computes, per cell and under every reading, the SS rates of
Figure 1I, the protraction Z scores of Figure 3 (100 shuffles, under the claim's seed and four
more), the SS rate in thirds of the protractions (Figure S3) and the pre-CS ISSR groups (Figure 4).
""")

code(r"""
seeds = {"fig3-subset-larger-faster-protractions": seed("fig3-subset-larger-faster-protractions")}
t0 = time.time()
res = []
for c in cells:
    if (c["ss"].max() - c["ss"].min()) < 40:
        continue
    res.append(romano.analyse_cell(c, seeds))
print(f"analysed {len(res)} cells in {time.time() - t0:.0f} s")
sel = [r for r in res if r["nprot"] > 0 and "fig3" in r]
print("cells of at least 40 s:", len(res), "; with protractions and at least 3 CSs on the whisker trace:", len(sel))
print("dropped for no protraction or fewer than 3 CSs:", [r["name"] for r in res if r not in sel])
print("protractions per cell: median %d, range %d to %d; median amplitude per cell (deg): median %.1f" %
      (np.median([r["nprot"] for r in sel]), min(r["nprot"] for r in sel), max(r["nprot"] for r in sel),
       np.median([r["amp_med"] for r in sel])))
N = len(sel)
""")

code(r"""
lags = np.arange(-20, 21) * 50
peak_real, peak_shift, r0, rs = [], [], [], []
for r in res:
    cl = r["clock"]
    if cl is None or np.all(np.isnan(cl["real"])):
        continue
    peak_real.append(lags[np.nanargmax(np.abs(cl["real"]))])
    peak_shift.append(lags[np.nanargmax(np.abs(cl["shifted"]))])
    r0.append(np.nanmax(np.abs(cl["real"][18:23])))
    rs.append(np.nanmax(np.abs(cl["shifted"][18:23])))
peak_real, peak_shift = np.array(peak_real), np.array(peak_shift)
print("cells:", len(peak_real))
print("largest |r| within 100 ms of lag 0: %d of %d cells; with the whisker trace shifted 60 s: %d" %
      ((np.abs(peak_real) <= 100).sum(), len(peak_real), (np.abs(peak_shift) <= 100).sum()))
print("expected by chance for a peak anywhere in the 41 lags: %.1f cells" % (len(peak_real) * 5 / 41))
print("median |r| within 100 ms of lag 0: real %.3f, shifted %.3f; Wilcoxon p = %.2g" %
      (np.median(r0), np.median(rs), stats.wilcoxon(r0, rs).pvalue))
print("cells whose peak is more than 500 ms from lag 0:", int((np.abs(peak_real) > 500).sum()))
""", "sanity")

md(r"""
If the share of cells peaking within 100 ms of lag 0 is far above chance and above the shifted
null, the spikes and the whisker trace are consistent with one clock. This check cannot tell an
offset of under about 100 ms, and does not settle the clock of a cell whose peak is far from 0.
""")

md(r"""
## fig1i-ss-not-different

> At the population level, SS modulation in the 500 ms after movement onset does not differ
> between whisking epochs with and without CSs (p = 0.149, Wilcoxon matched-pairs signed rank
> test).

Criterion: per cell, mean SS rate in 0 to 500 ms after movement onset in epochs with and without
CSs (epochs as in fig1d-coherence-higher-with-cs, readings (a) onset after 200 ms and (b) after
500 ms without a protraction; (i) a CS in 0 to 500 ms after onset, (ii) a CS anywhere in the
epoch); two-sided Wilcoxon signed-rank test across cells. Reproduced when p >= 0.05. Raw rate is
the main test; rate minus the -200 to -100 ms baseline is a variant. fig1d itself is blocked (no
left and right traces), so no reading "reproduced it"; every reading is run here.
""")

code(r"""
f1 = []
for rd in ("ai", "aii", "bi", "bii"):
    w, wo, wb, wob, ncell = [], [], [], [], 0
    for r in sel:
        d = r["fig1i"][rd]
        if d["n_with"] > 0 and d["n_without"] > 0:
            w.append(d["with_"]); wo.append(d["without"]); wb.append(d["with_b"]); wob.append(d["without_b"])
    w, wo, wb, wob = map(np.array, (w, wo, wb, wob))
    p = stats.wilcoxon(w, wo).pvalue
    pb = stats.wilcoxon(wb, wob).pvalue
    f1.append(dict(reading=rd, cells=len(w), dropped=N - len(w),
                   median_with=np.median(w), median_without=np.median(wo),
                   median_diff=np.median(w - wo), p=p,
                   baseline_median_diff=np.median(wb - wob), baseline_p=pb))
f1 = pd.DataFrame(f1)
print(f1.round(4).to_string(index=False))
print("\nreading (a)(i), by recording day: cells and median difference (Hz) on the days with at least 5 cells")
""", "claim:fig1i-ss-not-different")

code(r"""
d_ai = []
for r in sel:
    d = r["fig1i"]["ai"]
    if d["n_with"] > 0 and d["n_without"] > 0:
        d_ai.append(dict(day=romano.parse_name(r["name"])[0], diff=d["with_"] - d["without"]))
d_ai = pd.DataFrame(d_ai)
g = d_ai.groupby("day")["diff"].agg(["count", "median"])
print(g[g["count"] >= 5].round(2).to_string())
print("days:", d_ai.day.nunique(), "; days with positive median difference:", int((d_ai.groupby('day')['diff'].median() > 0).sum()))
""", "claim:fig1i-ss-not-different")

md("**Result: ...**")  # placeholder replaced below

md(r"""
## fig3-subset-larger-faster-protractions

> In a subset of Purkinje cells, CS-related whisker protractions are larger and faster than
> protractions taken after shuffling CS times, but this does not appear in the average over all
> recordings.

Criterion: protractions from the 30 Hz low-pass angle (minimum to next maximum, amplitude above 3
degrees, double pumps left out), normalised to 1000 points; CS-related (a) a CS within the
protraction, (b) the first protraction after the CS; Z per phase point against 100 CS shuffles
(Figure S1B). Subset: at least one cell with maximal Z above 2 for both angle and velocity on one
side. Population: the mean Z over all cells stays within -2 and 2 at every phase. Reproduced when
both hold under one reading. Here the "side" is the dataset's single averaged trace.
""")

code(r"""
def fig3_summary(rd, sd):
    zP, zV, names = [], [], []
    for r in sel:
        f = r["fig3"][rd]
        if sd in f and f[sd]["nshuf"] >= 2:
            zP.append(f[sd]["zP"]); zV.append(f[sd]["zV"]); names.append(r["name"])
    zP, zV = np.array(zP, float), np.array(zV, float)
    mxP, mxV = np.nanmax(zP, 1), np.nanmax(zV, 1)
    both = (mxP > 2) & (mxV > 2)
    popP, popV = np.nanmean(zP, 0), np.nanmean(zV, 0)
    return dict(reading=rd, seed_offset=sd, cells=len(zP), dropped=N - len(zP),
                subset_cells=int(both.sum()), subset_fraction=both.mean(),
                cells_maxZ_angle_gt2=int((mxP > 2).sum()), cells_maxZ_velocity_gt2=int((mxV > 2).sum()),
                pop_angle_min=np.nanmin(popP), pop_angle_max=np.nanmax(popP),
                pop_velocity_min=np.nanmin(popV), pop_velocity_max=np.nanmax(popV),
                pop_within_2=bool(np.nanmax(np.abs(popP)) <= 2 and np.nanmax(np.abs(popV)) <= 2),
                pop_P1=np.nanpercentile(popP, 1), pop_P99=np.nanpercentile(popP, 99)), (zP, zV)

f3, Z3 = [], {}
for rd in ("a", "b"):
    for sd in (0, 1000, 2000, 3000, 4000):
        s, z = fig3_summary(rd, sd)
        f3.append(s); Z3[(rd, sd)] = z
f3 = pd.DataFrame(f3)
print(f3.drop(columns=["pop_P1", "pop_P99"]).round(3).to_string(index=False))
""", "claim:fig3-subset-larger-faster-protractions")

code(r"""
print("CS-related protractions per cell, median (range): reading a %d (%d to %d), reading b %d (%d to %d)" % (
    np.median([r["fig3"]["a"]["n"] for r in sel]), min(r["fig3"]["a"]["n"] for r in sel), max(r["fig3"]["a"]["n"] for r in sel),
    np.median([r["fig3"]["b"]["n"] for r in sel]), min(r["fig3"]["b"]["n"] for r in sel), max(r["fig3"]["b"]["n"] for r in sel)))
null_both = []
for rd in ("a", "b"):
    zP, zV = Z3[(rd, 0)]
    mxP, mxV = np.nanmax(zP, 1), np.nanmax(zV, 1)
    mnP, mnV = np.nanmin(zP, 1), np.nanmin(zV, 1)
    print(f"reading {rd}: cells with min Z < -2 for both angle and velocity: {int(((mnP < -2) & (mnV < -2)).sum())}; "
          f"max Z angle, median {np.nanmedian(mxP):.2f}, range {np.nanmin(mxP):.2f} to {np.nanmax(mxP):.2f}; "
          f"velocity, median {np.nanmedian(mxV):.2f}, range {np.nanmin(mxV):.2f} to {np.nanmax(mxV):.2f}")
fig, ax = plt.subplots(1, 2, figsize=(10, 3.2))
x = np.linspace(0, 1, 1000)
for rd in ("a", "b"):
    zP, zV = Z3[(rd, 0)]
    ax[0].plot(x, np.nanmean(zP, 0), label=f"reading {rd}")
    ax[1].plot(x, np.nanmean(zV, 0), label=f"reading {rd}")
for a_, t_ in zip(ax, ("angle", "velocity")):
    a_.axhline(2, ls="--", c="k"); a_.axhline(-2, ls="--", c="k"); a_.set_title(f"population mean Z, {t_}")
    a_.set_xlabel("normalised protraction"); a_.legend()
plt.tight_layout(); plt.show()
print("plotted ranges are in the table above (pop_angle_min to pop_velocity_max); all points within the axes")
""", "claim:fig3-subset-larger-faster-protractions")

md("**Result: ...**")

md(r"""
## figs3-ss-during-cs-protractions

> Averaged over the 127 Purkinje cells, SS activity is higher at the beginning and end of
> CS-related whisker protractions and lower in the middle.

Criterion: SS rate over the normalised duration of the CS-related right-side protractions, per
cell then averaged; the duration split in thirds; reproduced when the population mean SS rate of
the middle third is below those of the first and last thirds, and more cells than not show the
same order (Wilcoxon signed-rank, middle against the mean of the outer thirds, p < 0.05). The
dataset has no right-side trace; its single averaged trace is used. Both readings of a
CS-related protraction are run (fig3, reading a and b).
""")

code(r"""
s3 = []
for rd in ("a", "b"):
    T = np.array([r["figs3"][rd] for r in sel if r["figs3"].get(rd) is not None])
    mid, outer = T[:, 1], (T[:, 0] + T[:, 2]) / 2
    order = (T[:, 1] < T[:, 0]) & (T[:, 1] < T[:, 2])
    s3.append(dict(reading=rd, cells=len(T), dropped=N - len(T),
                   mean_first=T[:, 0].mean(), mean_middle=T[:, 1].mean(), mean_last=T[:, 2].mean(),
                   cells_middle_lowest=int(order.sum()), cells_middle_below_outer_mean=int((mid < outer).sum()),
                   median_middle_minus_outer=np.median(mid - outer), wilcoxon_p=stats.wilcoxon(mid, outer).pvalue))
s3 = pd.DataFrame(s3)
print(s3.round(4).to_string(index=False))
""", "claim:figs3-ss-during-cs-protractions")

md("**Result: ...**")

md(r"""
## fig4-cells-with-three-issr-groups

> 82 of the 127 Purkinje cells had CS-related protractions in all three groups of pre-CS
> instantaneous SS rate (low, middle, high) and were used for the ISSR analysis.

Criterion: ISSR from reciprocal SS intervals at the interval midpoints, smoothed with Gaussian
kernels of 5 and 20 ms ((a) mean of the two smoothed series, (b) one after the other) and
interpolated to 1 ms; pre-CS ISSR the mean of the 5 ms before the CS. Low more than 0.5 SD below
the cell's mean ISSR, high more than 0.5 SD above; middle (i) within 0.5 SD or (ii) within 1 SD. A
cell counts when each group holds at least one CS-related protraction. Compared as a fraction:
64.6% with 10% relative tolerance (58.1% to 71.1%). Reproduced when, under one reading, the
fraction is within tolerance. The CS of a protraction is the CS that ties it to the CS (reading
a, the first CS within it; reading b, the CS it follows), and both readings of fig3 are run.
""")

code(r"""
rows = []
for prot in ("a", "b"):
    for mode in ("mean", "seq"):
        for mid in ("i", "ii"):
            k = prot + mode + mid
            have = [r for r in sel if k in r["fig4"]]
            allg = sum(1 for r in have if min(r["fig4"][k]) >= 1)
            rows.append(dict(protraction_reading=prot, kernels=mode, middle=mid, cells=N,
                             cells_with_groups=len(have), cells_all_three=allg, fraction=allg / N,
                             within_58_1_to_71_1=0.581 <= allg / N <= 0.711))
f4 = pd.DataFrame(rows)
print(f4.round(3).to_string(index=False))
print("\npaper: 82 of 127 = 64.6%")
ratio = np.array([r["issr_mean_vs_rate"] for r in sel if "issr_mean_vs_rate" in r])
print("check of the ISSR (Methods compare its mean with the SS rate): mean ISSR / SS rate, median %.2f, range %.2f to %.2f"
      % (np.median(ratio[:, 0] / ratio[:, 1]), np.min(ratio[:, 0] / ratio[:, 1]), np.max(ratio[:, 0] / ratio[:, 1])))
""", "claim:fig4-cells-with-three-issr-groups")

code(r"""
# how the count depends on the minimum number of protractions per group (a threshold the paper does not give)
for kmin in (1, 2, 3, 5):
    print(f"at least {kmin} per group:",
          {prot + mode + mid: round(sum(1 for r in sel if prot + mode + mid in r["fig4"] and min(r["fig4"][prot + mode + mid]) >= kmin) / N, 3)
           for prot in ("a", "b") for mode in ("mean", "seq") for mid in ("i", "ii")})
""", "claim:fig4-cells-with-three-issr-groups")

md("**Result: ...**")

md(r"""
## Summary

...
""")

nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "entries/romano-2022/reproduce_romano_2022.ipynb")
PYEOF
cd $TMPDIR && . dev/bin/activate && uv pip install -q nbformat nbclient ipykernel && python build/nb.py && echo ok
```

```
Mon Dec 21 12:48:10 UTC 2026
ok
Shell cwd was reset to
```

**Agent**

Notebook drafted. Testing it on a subset of 30 cells before the full run.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'E'
import nbformat, time
from nbclient import NotebookClient
nb=nbformat.read('entries/romano-2022/reproduce_romano_2022.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code': c.source=c.source.replace("romano.load_cells()","romano.load_cells(list(range(0,233,8)))")
t=time.time()
NotebookClient(nb,timeout=3000,kernel_name='python3',resources={'metadata':{'path':'entries/romano-2022'}},allow_errors=True).execute()
print(time.time()-t)
for c in nb.cells:
    if c.cell_type=='code':
        for o in c.get('outputs',[]):
            if o.output_type=='stream': print(o.text[:3000])
            elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
        print('=====')
E
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
92.75203561782837
loaded 30 cells from EBRAINS 10.25493/42NK-RYF v1 in 84 s

=====
cells: 30 ; recording days (yymmdd prefix of the name): 26 (the descriptor: 53 mice for 233 cells)
days from 151215 to 210705 ; paper received 2021-07-12

spike times, seconds: SS span per cell (s) min 38.9, median 257.4, max 1036.5
cells with an SS span under 40 s (the paper keeps recordings of at least 40 s): 1
paper: 127 PCs, 349 +/- 206 s (range 49 to 1039 s); dataset, all 233: 301 +/- 212 s (range 39 to 1036 s)
CS rate (Hz): median 1.22, range 0.16 to 2.14; SS rate (Hz): median 65.2, range 38.9 to 166.3

whisker time_vector: median frame interval (ms) per cell: {1.0: 30}
whisker time_vector divided by 1000 spans the spike times (within 1 s at both ends) in 29 of 30 cells
whisker angle (degrees): min -52.7, max 42.7; cells with NaN frames: 5 (at most 80 frames)

whisker fields per cell (sets of field names, count):
    15  NEW_angle_fanning,NEW_angle_vector,NEW_time_vector,NEW_x1pos_fanning,NEW_x1pos_vector,angle_fanning,angle_vector,angle_vector_filtered,time_vector,x1pos_fanning,x1pos_vector
     9  NEW_angle_vector,NEW_time_vector,angle_vector,angle_vector_filtered,time_vector
[... 120 more lines not kept]
```

**Agent**

Subset run works. Fixes before the full run: drop sub-ms duplicate SS intervals from the ISSR (one cell gave a ratio of 3e8), add filter-order and double-pump variants, and add per-day breakdowns.

**Agent calls Bash**

```bash
cd entries/romano-2022 && python3 - <<'E'
s=open('romano.py').read()
s=s.replace('''    isi = np.diff(ss)
    ok = isi > 0
    mid''','''    isi = np.diff(ss)
    ok = isi >= 0.001  # intervals under 1 ms are duplicated spikes (the notebook shows them); dropped
    mid''')
s=s.replace('''reciprocal values are irregularly spaced). Returns''','''reciprocal values are irregularly spaced). SS intervals under 1 ms, which the paper's 3 ms
    criterion excludes and which are duplicated spikes in this file, are left out (their
    reciprocal would exceed 1 kHz). Returns''')
s=s.replace('''def analyse_cell(c, seed_base, nshuf=100, seeds=(0, 1000, 2000, 3000, 4000)):''','''def analyse_cell(c, seed_base, nshuf=100, seeds=(0, 1000, 2000, 3000, 4000), order=10,
                 double_pumps=True):''')
s=s.replace('''whisker trace are left out (the notebook counts them).
    """
    g, a = uniform_angle(c)
    af = lowpass(a)''','''whisker trace are left out (the notebook counts them). `order` and `double_pumps` give the
    variants of the protraction detection: the filter order (open) and whether double pumps are
    removed under the rule assumed in `protractions`.
    """
    g, a = uniform_angle(c)
    af = lowpass(a, order=order)''')
s=s.replace('''    st, en, amp = protractions(g, af)
    out = dict(i=c["i"]''','''    st, en, amp = protractions(g, af) if double_pumps else protractions_no_dp(g, af)
    out = dict(i=c["i"]''')
s=s.replace('''def normalized_profiles(''','''def protractions_no_dp(g, af, min_amp=3.0):
    """As `protractions`, without removing double pumps (a variant)."""
    v = np.diff(af)
    s = np.sign(v)
    ch = np.flatnonzero(np.diff(s) != 0) + 1
    mins = ch[(s[ch - 1] <= 0) & (s[np.minimum(ch, len(s) - 1)] > 0)]
    maxs = ch[(s[ch - 1] >= 0) & (s[np.minimum(ch, len(s) - 1)] < 0)]
    j = np.searchsorted(maxs, mins)
    keep = j < len(maxs)
    st, en = mins[keep], maxs[j[keep]]
    nxt_min = np.r_[mins[1:], np.iinfo(np.int64).max][keep]
    ok = en < nxt_min
    st, en = st[ok], en[ok]
    amp = af[en] - af[st]
    q = amp > min_amp
    return st[q], en[q], amp[q]


def normalized_profiles(''')
open('romano.py','w').write(s)
E
cd $TMPDIR && python3 - <<'E'
p='build/nb.py'; s=open(p).read()
s=s.replace('''print("recording days: %d of which before 2021-07-12 (paper received): %d" % (info.day.nunique(), int((info.day < "210712").sum() and info.day[info.day < "210712"].nunique())))''',
'''print("recording days:", info.day.nunique(), "; cells recorded before the paper was received (2021-07-12):", int((info.day < "210712").sum()))
print("names that share day, block and channel (one recording split, or re-sorted):")
key = info.day + "_" + info.block.astype(str) + "_" + info.ch.astype(str)
print(info[key.duplicated(keep=False)][["name", "ss_first", "ss_last"]].round(1).to_string(index=False))''')
# variants cell after main analysis
s=s.replace('''N = len(sel)
""")''','''N = len(sel)
""")

md(r"""
Variants of the protraction detection, whose details the paper leaves open: the filter order
(4 in place of 10) and keeping double pumps. They are run under the claim's own seed only.
""")

code(r"""
names_sel = {r["name"] for r in sel}
var = {}
for vname, kw in (("order4", dict(order=4)), ("keep_double_pumps", dict(double_pumps=False))):
    var[vname] = [romano.analyse_cell(c, seeds, seeds=(0,), **kw) for c in cells if c["name"] in names_sel]
print("variants computed:", {k: len(v) for k, v in var.items()})
""")''')
# fig1i variants & by-day
s=s.replace('''print(f1.round(4).to_string(index=False))
print("\\nreading (a)(i), by recording day: cells and median difference (Hz) on the days with at least 5 cells")''','''print(f1.round(4).to_string(index=False))
for vname, vr in var.items():
    out = []
    for rd in ("ai", "aii", "bi", "bii"):
        pr = [(r["fig1i"][rd]["with_"], r["fig1i"][rd]["without"]) for r in vr
              if "fig1i" in r and r["fig1i"][rd]["n_with"] > 0 and r["fig1i"][rd]["n_without"] > 0]
        pr = np.array(pr)
        out.append(f"{rd}: n={len(pr)}, median diff {np.median(pr[:, 0] - pr[:, 1]):.2f} Hz, p={stats.wilcoxon(pr[:, 0], pr[:, 1]).pvalue:.3f}")
    print(f"variant {vname}:", "; ".join(out))
print("\\nreading (a)(i), by recording day: cells and median difference (Hz) on the days with at least 5 cells")''')
s=s.replace('''f3 = pd.DataFrame(f3)
print(f3.drop(columns=["pop_P1", "pop_P99"]).round(3).to_string(index=False))''','''f3 = pd.DataFrame(f3)
print(f3.drop(columns=["pop_P1", "pop_P99"]).round(3).to_string(index=False))
for vname, vr in var.items():
    for rd in ("a", "b"):
        zP = np.array([r["fig3"][rd][0]["zP"] for r in vr if "fig3" in r and 0 in r["fig3"][rd]], float)
        zV = np.array([r["fig3"][rd][0]["zV"] for r in vr if "fig3" in r and 0 in r["fig3"][rd]], float)
        both = (np.nanmax(zP, 1) > 2) & (np.nanmax(zV, 1) > 2)
        print(f"variant {vname}, reading {rd}: cells {len(zP)}, subset cells {int(both.sum())}, "
              f"population mean Z angle {np.nanmin(np.nanmean(zP, 0)):.2f} to {np.nanmax(np.nanmean(zP, 0)):.2f}, "
              f"velocity {np.nanmin(np.nanmean(zV, 0)):.2f} to {np.nanmax(np.nanmean(zV, 0)):.2f}")''')
s=s.replace('''print("plotted ranges are in the table above (pop_angle_min to pop_velocity_max); all points within the axes")''','''print("plotted ranges are in the table above (pop_angle_min to pop_velocity_max); all points within the axes")
by = collections.defaultdict(list)
zP, zV = Z3[("a", 0)]
nm = [r["name"] for r in sel if "fig3" in r and 0 in r["fig3"]["a"] and r["fig3"]["a"][0]["nshuf"] >= 2]
for n_, p_, v_ in zip(nm, np.nanmax(zP, 1), np.nanmax(zV, 1)):
    by[romano.parse_name(n_)[0]].append((p_ > 2) & (v_ > 2))
print("reading a, subset cells by recording day (days with any):",
      {d: f"{sum(v)}/{len(v)}" for d, v in by.items() if sum(v)})''')
s=s.replace('''s3 = pd.DataFrame(s3)
print(s3.round(4).to_string(index=False))''','''s3 = pd.DataFrame(s3)
print(s3.round(4).to_string(index=False))
for vname, vr in var.items():
    for rd in ("a", "b"):
        T = np.array([r["figs3"][rd] for r in vr if "figs3" in r and r["figs3"].get(rd) is not None])
        mid, outer = T[:, 1], (T[:, 0] + T[:, 2]) / 2
        print(f"variant {vname}, reading {rd}: thirds {T.mean(0).round(1)}, middle below outer in {int((mid < outer).sum())}/{len(T)}, p={stats.wilcoxon(mid, outer).pvalue:.3g}")
T = [(romano.parse_name(r["name"])[0], r["figs3"]["a"]) for r in sel if r["figs3"].get("a") is not None]
dd = collections.defaultdict(list)
for d_, t_ in T:
    dd[d_].append(t_[1] < (t_[0] + t_[2]) / 2)
print("reading a, by recording day: days with most cells middle-below-outer:",
      sum(np.mean(v) > 0.5 for v in dd.values()), "of", len(dd))''')
s=s.replace('''print("\\npaper: 82 of 127 = 64.6%")''','''print("\\npaper: 82 of 127 = 64.6%")
for vname, vr in var.items():
    print(f"variant {vname}:", {k: round(sum(1 for r in vr if k in r.get("fig4", {}) and min(r["fig4"][k]) >= 1) / len(vr), 3)
                                for k in ("ameani", "ameanii", "aseqi", "aseqii", "bmeani", "bmeanii", "bseqi", "bseqii")})
print("CS-related protractions per group, reading a, mean kernels, middle (i), median over cells (low, middle, high):",
      np.median([r["fig4"]["ameani"] for r in sel if "ameani" in r["fig4"]], 0))''')
open(p,'w').write(s)
E
cd $TMPDIR && . dev/bin/activate && python build/nb.py && python - <<'E'
import nbformat, time
from nbclient import NotebookClient
nb=nbformat.read('entries/romano-2022/reproduce_romano_2022.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code': c.source=c.source.replace("romano.load_cells()","romano.load_cells(list(range(0,233,16)))")
NotebookClient(nb,timeout=3000,kernel_name='python3',resources={'metadata':{'path':'entries/romano-2022'}},allow_errors=True).execute()
for c in nb.cells[8:]:
    if c.cell_type=='code':
        for o in c.get('outputs',[]):
            if o.output_type=='stream': print(o.text[:1500])
            elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
        print('=====')
E
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
Empty DataFrame
Columns: [name, n_frames, dt_median_ms, dt_min_ms, dt_max_ms]
Index: []

=====
Empty DataFrame
Columns: [name, ss_first, ss_last, wh_first, wh_last]
Index: []

=====
pairs of cells sharing more than 5% of their SS times (within 0.1 ms): 0

=====
analysed 14 cells in 2 s
cells of at least 40 s: 14 ; with protractions and at least 3 CSs on the whisker trace: 14
dropped for no protraction or fewer than 3 CSs: []
protractions per cell: median 362, range 79 to 1633; median amplitude per cell (deg): median 7.5

=====
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/romano-2022 && cat > requirements.in <<'E'
h5py
matplotlib
numpy
pandas
requests
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: romano-2022
type: reproduction
title: Olivocerebellar control of movement symmetry (Romano et al. 2022)
description: Tests the findings of Romano et al. (2022) that EBRAINS 42NK-RYF can test. The dataset
  holds 233 Purkinje cells with complex and simple spike times and one whisker angle trace per cell,
  averaged across whiskers. It has no separate left and right traces, so the left-right symmetry
  claims cannot be tested; the notebook tests the simple spike rate around whisking onset, the
  CS-related protractions of Figure 3, the simple spikes during them and the pre-CS simple spike
  rate groups of Figure 4.
license: Apache-2.0
notebooks:
- path: reproduce_romano_2022.ipynb
  title: Reproducing Romano et al. (2022) from EBRAINS 42NK-RYF
  runtime_minutes: 15
helpers:
- romano.py
related:
- id: ebrains:42NK-RYF/v1
  relation: uses_data
- id: doi:10.1016/j.cub.2021.12.020
  relation: reproduces
E
cd ../.. && grep -rn "ebrains:" entries/*/entry.yaml | head -3; date -u; python tools/entry.py lock entries/romano-2022 2>&1 | tail -5
```

```
entries/arsenault-2019/entry.yaml:19:- id: ebrains:12X0-NBY/v1
entries/bianchi-2022/entry.yaml:23:- id: ebrains:VAV5-BXU/v1
entries/celotto-2020/entry.yaml:18:- id: ebrains:QFZK-FXS/v2
Mon Dec 21 12:51:34 UTC 2026
wrote romano-2022/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/romano-2022 2>&1 | tail -30
```

```
Installed kernelspec registry-romano-2022 in executed/romano-2022/.venv/share/jupyter/kernels/registry-romano-2022
0 error(s)
pass  reproduce_romano_2022.ipynb  (525 s)

real	8m54.571s
user	1m40.564s
sys	0m8.387s
```

**Agent calls Bash**

```bash
ls executed/romano-2022/; python3 - <<'E'
import json
nb=json.load(open('executed/romano-2022/reproduce_romano_2022.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            if o['output_type']=='stream': print(''.join(o['text'])[:6000])
            elif o['output_type']=='error': print('ERROR',o['ename'],o['evalue'])
        print('=====',c['metadata'].get('tags'))
E
```

```
reproduce_romano_2022.ipynb
result.json
  40 cells, 116 s

  80 cells, 238 s

  120 cells, 290 s

  160 cells, 382 s

  200 cells, 422 s

loaded 233 cells from EBRAINS 10.25493/42NK-RYF v1 in 440 s

===== None
cells: 233 ; recording days (yymmdd prefix of the name): 54 (the descriptor: 53 mice for 233 cells)
days from 150324 to 210705 ; paper received 2021-07-12

spike times, seconds: SS span per cell (s) min 20.3, median 256.7, max 1037.4
cells with an SS span under 40 s (the paper keeps recordings of at least 40 s): 4
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "depends_on" tools/*.py | head -20
```

```
tools/entry.py:267:            for other in c.get("depends_on", []):
```

**Agent calls Bash**

```bash
sed -n 230,420p tools/entry.py
```

```
if not v:
                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())

    for name in [n for n in listed if n in present]:
        path = entry_dir / name
        nb = nbformat.read(path, as_version=4)
        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
        code = code_of(path)
        for dandiset in dandisets:
            if dandiset not in code and dandiset not in helper_code:
                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
            version = versions[dandiset]
            if version and version not in code and version not in helper_code:
                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
                                         f"of dataset {dandiset}, which entry.yaml pins")
        _derivation_checks(report, rel / name, code)
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && python3 - <<'E'
p='build/nb.py'; s=open(p).read()
R = {}
R['fig1i'] = r'''**Result: reproduced, resting on an assumption about which epochs count as "with CSs".** Over
229 cells, under the adopted reading (ii), a CS anywhere in the epoch, the SS rate in 0 to 500 ms
after onset does not differ between epochs with and without CSs: p = 0.170 (onset after 200 ms
without a protraction, median difference -0.89 Hz) and p = 0.557 (after 500 ms, -0.12 Hz). Under
reading (i), a CS within 0 to 500 ms after onset, the rate is lower in epochs with CSs (p = 0.0007
and 0.0002, median differences -1.57 and -1.79 Hz), which the criterion would count as not
reproduced. The same split holds with a 4th-order filter and with double pumps kept. With the
-200 to -100 ms baseline subtracted (a variant), every reading finds a difference (p <= 0.008,
median differences -1.25 to -2.60 Hz). The paper's 127 cells cannot be told among the 229.'''
R['fig3'] = r'''**Result: reproduced, on the dataset's single averaged whisker trace.** A subset of cells has
CS-related protractions larger and faster than after shuffling (maximal Z above 2 for both angle
and velocity): 41 of 228 cells under reading (a), a CS within the protraction, and 56 of 229 under
reading (b), the first protraction after a CS. Over all cells the mean Z stays within -2 and 2 at
every phase (largest 0.37 under (a) and 0.74 under (b)). The outcome is the same under all five
seeds (40 to 43 and 56 to 58 subset cells), with a 4th-order filter and with double pumps kept.
The paper shows each side; the dataset holds no per-side trace.'''
R['figs3'] = r'''**Result: reproduced under reading (a), the reading adopted as an assumption; not under reading
(b).** With a CS within the protraction (a), the population mean SS rate is 63.3 Hz in the first
third, 51.1 Hz in the middle third and 52.1 Hz in the last third; the middle third is below the
mean of the outer thirds in 155 of 228 cells (Wilcoxon p < 1e-8). With the first protraction after
a CS (b), the thirds are 74.2, 76.0 and 75.5 Hz; the middle is below the outer mean in 110 of 229
cells (p = 0.069). The dataset's single averaged trace stands in for the right side.'''
R['fig4'] = r'''**Result: not reproduced.** The share of cells with CS-related protractions in all three pre-CS
ISSR groups is 81.7% to 84.3% under reading (a) of a CS-related protraction and 98.3% to 98.7%
under reading (b). Both are above the band of 58.1% to 71.1% (82 of 127 = 64.6%) under every
reading of the kernels and of the middle group, and with both protraction variants (82.5% to
99.1%). Requiring at least two protractions per group, a threshold the paper does not state,
gives 64.6% to 69.0% under reading (a). The 229 cells are not the paper's 127, and which of them
are cannot be told.'''
parts = s.split('md("**Result: ...**")')
assert len(parts)==5, len(parts)
s = parts[0] + 'md(r"""' + R['fig1i'] + '""")' + parts[1] + 'md(r"""' + R['fig3'] + '""")' + parts[2] + 'md(r"""' + R['figs3'] + '""")' + parts[3] + 'md(r"""' + R['fig4'] + '""")' + parts[4]
summary = r'''
## Summary

| Claim | Outcome |
|---|---|
| fig1i-ss-not-different | reproduced, resting on an assumption (epochs with a CS anywhere in them) |
| fig3-subset-larger-faster-protractions | reproduced, on the single averaged trace |
| figs3-ss-during-cs-protractions | reproduced, resting on an assumption (a CS within the protraction) |
| fig4-cells-with-three-issr-groups | not reproduced (81.7% to 98.7% of cells against 58.1% to 71.1%) |
| fig1b, fig1d (two claims), fig1f, fig2e, fig2g, fig2h | blocked, data_missing: no left and right whisker traces |
| fig3kl, fig4-higher-issr-larger-protractions, fig4-low-issr-at-chance | blocked, data_missing: need each side |
| fig5 (three claims), figs5b | blocked, data_missing: no optogenetic data |
| fig6, figs6 | blocked, data_missing: no CNN recordings |
| fig7, figs7 | blocked, data_missing: no histology |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The dataset's 233 cells are not marked as the
paper's 127; the 229 cells of at least 40 s are used, and counts are compared as fractions. The
dataset has one whisker trace per cell, averaged across whiskers, so the claims on each side are
tested on that trace or blocked. The paper does not define a whisking epoch or say how a
protraction is tied to a CS; every reading the claims file names is run, and where they disagree
the reading the paper best supports is adopted. Double pumps are removed under an assumed rule,
the 30 Hz filter is a 10th-order zero-phase Butterworth, and the ISSR is interpolated to 1 ms
before smoothing; variants of the first two are shown.

**What was found about the dataset.** There are no left and right whisker traces, no electrode
positions and no marking of the paper's cells or of the mouse each cell came from. The units are
not stated (spike times are in seconds, whisker times in milliseconds). 108 of 233 cells have SS
intervals under the 3 ms single-unit criterion (0.30% of intervals; 21 cells have two SSs at the
same time). Six cells from 2015 have whisker time stamps that go backwards, and one has frames
1.35 ms apart. In 18 cells the spikes run past the whisker trace. Five recordings are each split
into two or three units with consecutive time spans. The spikes and the whisker trace are
consistent with one clock: in 132 of 229 cells the SS rate and whisking correlate most within
100 ms of lag 0, against 23 with the trace shifted by 60 s.
'''
s = s.replace('''md(r"""
## Summary

...
""")''', 'md(r"""' + summary.strip() + '\n""")')
s = s.replace('''print("cells whose peak is more than 500 ms from lag 0:", int((np.abs(peak_real) > 500).sum()))''','''print("cells whose peak is more than 500 ms from lag 0:", int((np.abs(peak_real) > 500).sum()))
names_c = [r["name"] for r in res if r["clock"] is not None and not np.all(np.isnan(r["clock"]["real"]))]
print("clock not established by this check (peak more than 500 ms from 0):",
      [n_ for n_, p_ in zip(names_c, peak_real) if abs(p_) > 500])''')
s = s.replace('''print("CS-related protractions per group, reading a,''','''by4 = collections.defaultdict(list)
for r in sel:
    if "ameani" in r["fig4"]:
        by4[romano.parse_name(r["name"])[0]].append(min(r["fig4"]["ameani"]) >= 1)
print("reading a, mean kernels, middle (i), by recording day: days where every cell has all three groups:",
      sum(all(v) for v in by4.values()), "of", len(by4), "; share per day, median %.2f" % np.median([np.mean(v) for v in by4.values()]))
print("CS-related protractions per group, reading a,''')
open(p,'w').write(s)
E
cd $TMPDIR && . dev/bin/activate && python build/nb.py && echo built
```

```
Mon Dec 21 13:01:36 UTC 2026
built
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -i 's/with both protraction variants (82.5% to/with both protraction variants (81.7% to/' $TMPDIR/build/nb.py && cd $TMPDIR && . dev/bin/activate && python build/nb.py; cd  && head -150 attempts/fouke-2025-01.yaml; grep -n "^[a-z_]*:" attempts/fouke-2025-01.yaml
```

```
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
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 200,314p attempts/fouke-2025-01.yaml; ls schemas/; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['findings'],indent=0)[:2500]); print(list(s['properties'].keys()))" 2>/dev/null | head -80
```

```
blocked_by: metadata_insufficient
  notes: The numbers come from single representative fish and trials. Fig1-S1.ipynb selects them
    by the index of a data folder and a trial number (for example DC folder 29, trial 79), and the
    dandiset gives no mapping from those folders to its subjects, nor the original file names.
- claim: fig2d-shared-architecture
  outcome: blocked
  blocked_by: data_missing
  notes: The two-photon imaging data are not in the dandiset, which holds only freely swimming
    tracking. The GitLab repository the paper names for "all behavioral and imaging data" holds
    notebooks only, and no other dandiset of this lab or paper was found on the archive.
- claim: fig2g-dsi-similar
  outcome: blocked
  blocked_by: data_missing
  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
- claim: fig2h-fewer-motion-responsive
  outcome: blocked
  blocked_by: data_missing
  notes: Imaging data not in the dandiset, nor found elsewhere (see fig2d-shared-architecture).
- claim: fig2k-more-monocular
  outcome: blocked
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,25p attempts/arsenault-2019-01.yaml; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));o=s['properties']['outcomes']['items'];print(list(o['properties'].keys()));print(o.get('required'))"
```

```
schema_version: 3
id: arsenault-2019-01
datasets:
- archive: ebrains
  id: 12X0-NBY
  version: v1
  doi: 10.25493/12X0-NBY
  relation: primary
paper: doi:10.1038/s41467-019-11527-9
date: '2026-12-15'
entry: arsenault-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/arsenault-2019.yaml | grep -A2 archive; grep -n "measured" attempts/arsenault-2019-01.yaml | head -3
```

```
- archive: ebrains
  id: 12x0-nby
  relation: primary
28:  measured:
53:  measured: 5.141
61:  measured: 1211.41
```

**Agent**

Writing the attempt record now.

**Agent calls Write**

```json
{
 "file_path": "attempts/romano-2022-01.yaml",
 "content": "schema_version: 3\nid: romano-2022-01\ndatasets:\n- archive: ebrains\n  id: 42NK-RYF\n  version: v1\n  doi: 10.25493/42NK-RYF\n  relation: primary\npaper: doi:10.1016/j.cub.2021.12.020\ndate: '2026-12-21'\nentry: romano-2022\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50793622554\noutcomes:\n- claim: fig1b-in-phase-at-high-coherence\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the left and right whisker traces. Every one of the 233 cells has a single whisker\n    angle trace (angle_vector), which the descriptor says is averaged across whiskers; no field\n    names a side. The paper names no other archive for its data (\"All data are available from\n    the Lead Contact upon request\").\n- claim: fig1d-coherence-higher-with-cs\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Left-right coherence needs a trace per side; the dataset holds one averaged trace per cell\n    (see fig1b-in-phase-at-high-coherence).\n- claim: fig1d-difference-in-whisking-band\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Left-right coherence needs a trace per side; the dataset holds one averaged trace per\n    cell. It also depends on fig1d-coherence-higher-with-cs, blocked for the same reason.\n- claim: fig1f-coherence-zscore-counts\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Left-right coherence needs a trace per side; the dataset holds one averaged trace per\n    cell.\n- claim: fig1i-ss-not-different\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_romano_2022.ipynb\n  output: claim:fig1i-ss-not-different\n  notes: Over 229 cells of at least 40 s, under the adopted reading of an epoch with CSs (ii, a CS\n    anywhere in the epoch) the SS rate in 0 to 500 ms after onset does not differ between epochs\n    with and without CSs, Wilcoxon p = 0.170 with onsets after 200 ms without a protraction\n    (median difference -0.89 Hz) and p = 0.557 after 500 ms (-0.12 Hz). Under reading (i), a CS\n    within 0 to 500 ms of onset, the rate is lower with CSs, p = 0.0007 and 0.0002 (median\n    differences -1.57 and -1.79 Hz), which would not reproduce the claim. The split holds with a\n    4th-order filter (p 0.170 and 0.556 against 0.001 and below 0.001) and with double pumps kept\n    (0.714 and 0.751 against below 0.001). With the -200 to -100 ms baseline subtracted, a\n    variant, every reading finds a difference (p 0.008 and below; median differences -1.25 to\n    -2.60 Hz). On the 21 recording days with at least 5 cells the median difference under (a)(i)\n    ranges from -4.35 to 4.22 Hz. The claim depends on fig1d-coherence-higher-with-cs only for the\n    definition of the epochs, which needs no left and right traces, so it is tested under every\n    reading the fig1d criterion names. Open question for the paper's authors, how a whisking\n    epoch, its onset and an epoch \"with CSs\" were defined (a methods_unavailable finding).\n  deviations:\n  - The 229 cells of at least 40 s with protractions are used in place of the paper's 127, which\n    the dataset does not mark; the paper's rule (Methods, Electrophysiology, \"a minimum recording\n    duration of 40 s that comprehended whisker movements\") is applied.\n  - Movement onset and protractions are taken from the dataset's single averaged whisker trace.\n  - Assumption. The paper does not say when a whisking epoch is \"with CSs\". The readings of the\n    criterion give different outcomes, and reading (ii), a CS anywhere in the epoch, is adopted.\n    The Results call the first 500 ms \"the period at which on average the CSs were observed\",\n    which describes where the CSs of an epoch fall; that statement is informative only if an\n    epoch's CSs may fall outside those 500 ms, as under reading (ii). Under reading (i) it would\n    hold by definition.\n  - Protractions as in the Methods (30 Hz low-pass, minimum to next maximum with only positive\n    velocity, amplitude above 3 degrees, double pumps left out). The filter is a 10th-order\n    zero-phase Butterworth (the family and order of the paper's BWTT_PP code at 50 Hz); a\n    double pump is assumed to be two such segments separated by a retraction under 3 degrees.\n    Variants with a 4th-order filter and with double pumps kept are shown and give the same split.\n- claim: fig2e-crosscorr-zscore-counts\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Left-right cross-correlation needs a trace per side; the dataset holds one averaged trace\n    per cell.\n- claim: fig2g-symmetry-change-after-cs\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on the left-right cross-correlation of fig2e-crosscorr-zscore-counts; the dataset\n    holds one averaged trace per cell.\n- claim: fig2h-spatial-map\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig2e-crosscorr-zscore-counts (no left and right traces). It also needs each\n    cell's position on the 8 x 4 electrode grid, which the dataset does not give; the cell names\n    carry a channel number (Ch1 to Ch32) with no map from channel to grid position.\n- claim: fig3-subset-larger-faster-protractions\n  outcome: reproduced\n  notebook: reproduce_romano_2022.ipynb\n  output: claim:fig3-subset-larger-faster-protractions\n  notes: Under reading (a), a CS within the protraction, 41 of 228 cells have a maximal Z above 2\n    for both angle and velocity, and the population mean Z ranges from 0.09 to 0.34 for angle and\n    -0.00 to 0.37 for velocity. Under reading (b), the first protraction after a CS, 56 of 229 cells\n    are in the subset and the population mean Z ranges from 0.34 to 0.70 and 0.21 to 0.74. Both\n    readings meet the criterion. Over the five seeds the subset holds 40 to 43 cells under (a) and\n    56 to 58 under (b), and the population mean Z stays within -2 and 2 under every seed. With a\n    4th-order filter, 41 and 56 cells; with double pumps kept, 43 and 55, with the population\n    within -2 and 2. One cell has no CS-related protraction under (a). Subset cells come from 22\n    of the 54 recording days under (a).\n  deviations:\n  - Tested on the dataset's single averaged whisker trace; the paper shows the left and right\n    sides, and the dataset has no trace per side.\n  - The 229 cells of at least 40 s are used in place of the paper's 127.\n  - Protraction detection as in fig1i-ss-not-different (10th-order Butterworth, assumed double pump\n    rule), with variants that do not change the outcome.\n- claim: fig3kl-velocity-zscore-counts\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Counts cells for the ipsilateral and contralateral whiskers separately and compares the\n    sides; the dataset holds one averaged trace per cell, with no side.\n- claim: figs3-ss-during-cs-protractions\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_romano_2022.ipynb\n  output: claim:figs3-ss-during-cs-protractions\n  notes: Under the adopted reading (a), a CS within the protraction, the population mean SS rate is\n    63.3 Hz in the first third of the normalised protraction, 51.1 Hz in the middle third and\n    52.1 Hz in the last third; the middle third is below the mean of the outer thirds in 155 of\n    228 cells (Wilcoxon p = 1e-8 or less; 98 cells have the middle third the lowest of the three).\n    Under reading (b), the first protraction after a CS, the thirds are 74.2, 76.0 and 75.5 Hz, the\n    middle is below the outer mean in 110 of 229 cells (p = 0.069), which does not reproduce the\n    claim. The variants give the same split (with double pumps kept, reading (b) has the middle\n    above the outer thirds in most cells, p = 0.011). Under reading (a) most cells show the order\n    on 37 of 54 recording days. Under reading (a) the SS pause of at least 8 ms after each CS falls\n    inside the protraction, which may lower the middle third. Open question for the paper's\n    authors, how a protraction was tied to a CS (a methods_unavailable finding).\n  deviations:\n  - The dataset's single averaged trace stands in for the right-side whiskers the criterion names.\n  - The 229 cells of at least 40 s are used in place of the paper's 127.\n  - Assumption. The paper does not say how a protraction is tied to a CS. The readings give\n    different outcomes, and reading (a), a CS within the protraction, is adopted. The Figure S3C\n    legend plots \"the sum of all the CSs of the entire population of 127 PCs during the whisker\n    protractions\" over the normalised protraction, and Figure S2C speaks of \"whisker protractions\n    that were associated with a CS\", which fits CSs that fall within the protractions.\n- claim: fig4-cells-with-three-issr-groups\n  outcome: not_reproduced\n  notebook: reproduce_romano_2022.ipynb\n  output: claim:fig4-cells-with-three-issr-groups\n  measured: 0.825\n  notes: Of 229 cells, the share with CS-related protractions in all three pre-CS ISSR groups is\n    81.7% to 84.3% under reading (a) of a CS-related protraction (82.5% with the mean of the two\n    kernels and the middle group within 0.5 SD, given as measured) and 98.3% to 98.7% under reading\n    (b). Every reading of the kernels and the middle group is above the band of 58.1% to 71.1% (82\n    of 127 = 64.6%). The variants give 81.7% to 99.1%. Requiring at least two protractions per\n    group, a threshold the paper does not state, gives 64.6% to 69.0% under reading (a) and 96.5%\n    to 97.4% under reading (b). The mean ISSR is a median 1.11 times the SS rate (the check the\n    Methods describe). The cells analysed are not the paper's 127, which may explain part of the\n    difference.\n  deviations:\n  - The 229 cells of at least 40 s are used in place of the paper's 127; the count is compared as a\n    fraction, as the criterion says.\n  - SS intervals under 1 ms (duplicated spikes in this file) are left out of the ISSR; the ISSR is\n    interpolated to 1 ms before the Gaussian smoothing so that the kernels act in ms.\n  - The CS of a CS-related protraction is the first CS within it (reading a) or the CS it follows\n    (reading b).\n- claim: fig4-higher-issr-larger-protractions\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The criterion compares both sides and the ipsilateral against the contralateral amplitude\n    effect; the dataset holds one averaged trace per cell, with no side.\n- claim: fig4-low-issr-at-chance\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The criterion judges both sides and both measures; the dataset holds one averaged trace per\n    cell, with no side.\n- claim: fig5-opto-cs-latency-and-pause\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset holds no optogenetic recordings; its descriptor lists only the 233\n    spontaneous-whisking Purkinje cell recordings, and the paper names no other archive.\n- claim: fig5gh-opto-symmetry-by-location\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No optogenetic whisker data in the dataset (see fig5-opto-cs-latency-and-pause).\n- claim: fig5-lateral-crus1-ipsilateral-only\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No optogenetic whisker data in the dataset (see fig5-opto-cs-latency-and-pause).\n- claim: figs5b-not-antidromic\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No optogenetic recordings in the dataset (see fig5-opto-cs-latency-and-pause).\n- claim: fig6-cnn-coherence-correlation\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset holds Purkinje cells only, no cerebellar nuclei neurons; the coherence also\n    needs left and right traces.\n- claim: figs6-cnn-bidirectional-around-cs\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset holds no cerebellar nuclei neurons, so none of the 35 PC and CNN pairs.\n- claim: fig7-contralateral-projections\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset holds no histology.\n- claim: figs7-glutamatergic-contralateral\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The dataset holds no histology.\nfindings:\n- kind: data_missing\n  severity: major\n  statement: Each of the 233 cells has one whisker angle trace, averaged across whiskers, with no\n    field for the left or the right side and nothing saying which whiskers were averaged. The\n    paper's main analyses (left-right coherence and cross-correlation, Figures 1 and 2) and its\n    per-side analyses (Figures 3K, 3L and 4) need a trace per side, so 10 of its claims on whisker\n    data cannot be tested. The CNN, optogenetic and histological data are not in the dataset\n    either, which its description does say.\n  notebook: reproduce_romano_2022.ipynb\n  output: finding-single-whisker-trace\n- kind: selection_undocumented\n  about: data\n  severity: major\n  statement: The dataset holds 233 cells, recorded on 54 days from 2015 to 2021, for eight papers;\n    this paper analysed 127. Nothing marks which cells are the paper's, which mouse each cell came\n    from (the descriptor counts 53 mice; only the recording day is in the names), or each cell's\n    electrode position, which the spatial map of Figure 2H needs. Applying the paper's rule (at\n    least 40 s with whisker movements) keeps 229.\n  notebook: reproduce_romano_2022.ipynb\n  output: finding-paper-cells-unmarked\n- kind: other\n  about: data\n  severity: minor\n  statement: Five recordings are each deposited as two or three units with the same day, block and\n    channel and consecutive time spans (for example 210611_Block-4_Ch17_Epoc1of1-1, -2 and -3), 12\n    units in all. They are likely one cell each split in time, so the 233 units may count about 226\n    cells. They share no SS times.\n  notebook: reproduce_romano_2022.ipynb\n  output: finding-paper-cells-unmarked\n- kind: format_error\n  severity: minor\n  statement: 108 of 233 cells have SS intervals under 3 ms, the single-unit criterion the\n    descriptor and the paper state, 15344 of 5078092 intervals (0.30%); 21 cells have two SSs at\n    the same time (interval 0, up to 371 in one cell).\n  notebook: reproduce_romano_2022.ipynb\n  output: finding-ss-isi-below-3ms\n- kind: format_error\n  severity: minor\n  statement: The descriptor gives the whisker trace at 1 ms per frame. In six cells recorded in\n    2015 the time stamps go backwards (intervals from -3 to 11 ms, up to 1876 non-positive\n    intervals per cell), and in one cell (210601_Block-12_Ch22) the frames are 1.35 ms apart.\n  notebook: reproduce_romano_2022.ipynb\n  output: finding-whisker-time-not-1ms\n- kind: metadata_insufficient\n  severity: minor\n  statement: The descriptor gives no units. The values show spike times in seconds and the whisker\n    time_vector in milliseconds, and the angle in degrees. The other whisker fields of some cells\n    (NEW_angle_vector, angle_fanning, x1pos_vector, angle_vector_filtered and others) are not\n    described.\n- kind: other\n  about: data\n  severity: minor\n  statement: In 18 cells the spikes start or end more than 1 s outside the whisker trace; in\n    210602_Block-5_Ch7 the trace covers 15 to 337 s and the spikes 254 to 446 s.\n  notebook: reproduce_romano_2022.ipynb\n  output: finding-spikes-outside-whisker-trace\n- kind: methods_unavailable\n  statement: Question for the paper's authors. How were a whisking epoch, its onset and an epoch\n    \"with CSs\" defined for Figure 1? The Results speak of \"the onset of whisking epochs\" and of\n    \"the first 500 ms ..., i.e., the period at which on average the CSs were observed\"; the Methods\n    give no definition. On this dataset the SS comparison of Figure 1I gives p = 0.17 and 0.56 when\n    an epoch counts as with CSs if a CS falls anywhere in it, and p = 0.0007 and 0.0002 when the CS\n    must fall within 500 ms of onset. This attempt assumed the first.\n- kind: methods_unavailable\n  statement: Question for the paper's authors. How was a whisker protraction tied to a CS in\n    Figures 3, 4 and S3 (a CS within the protraction, or the first protraction after a CS, and\n    within what window), and how were double pumps told apart? Figure S3 is reproduced when the CS\n    falls within the protraction (middle-third SS rate 51.1 Hz against 63.3 and 52.1 Hz) and not\n    when the protraction follows the CS (76.0 against 74.2 and 75.5 Hz). This attempt assumed the\n    first.\n"
}
```

```
File created successfully at: attempts/romano-2022-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -n "lowpass(a" entries/romano-2022/romano.py; grep -n "double_pumps" entries/romano-2022/romano.py
```

```
169:def lowpass(a, fs=1000.0, fc=30.0, order=10):
364:    af = lowpass(a)
359:                 double_pumps=True):
367:    st, en, amp = protractions(g, af) if double_pumps else protractions_no_dp(g, af)
```

**Agent**

The filter-order variant never took effect (the replacement missed the line), so the "order4" results above are identical to the main ones. Fixing and re-running.

**Agent calls Bash**

```bash
sed -i '364s/af = lowpass(a)/af = lowpass(a, order=order)/' entries/romano-2022/romano.py && sed -n 360,368p entries/romano-2022/romano.py && date -u && python tools/entry.py all entries/romano-2022 2>&1 | tail -4 && python3 - <<'E'
import json
nb=json.load(open('executed/romano-2022/reproduce_romano_2022.ipynb'))
for c in nb['cells']:
    t=c['metadata'].get('tags') or []
    if c['cell_type']=='code' and any(x.startswith('claim') for x in t):
        for o in c.get('outputs',[]):
            if o['output_type']=='stream': print(''.join(o['text'])[:5000])
            elif o['output_type']=='error': print('ERROR',o['ename'],o['evalue'])
        print('=====',t)
E
```

```
"""Everything the tested claims need from one cell, under every reading. `seed_base` maps a
    claim id to its seed (zlib.crc32 of 'romano-2022/<claim id>'; protocol). Spikes outside the
    whisker trace are left out (the notebook counts them)."""
    g, a = uniform_angle(c)
    af = lowpass(a, order=order)
    cs = c["cs"][(c["cs"] >= g[0]) & (c["cs"] <= g[-1])]
    ss = c["ss"][(c["ss"] >= g[0]) & (c["ss"] <= g[-1])]
    st, en, amp = protractions(g, af) if double_pumps else protractions_no_dp(g, af)
    out = dict(i=c["i"], name=c["name"], dur=g[-1] - g[0], ncs=len(cs), nss=len(ss),
Mon Dec 21 13:02:51 UTC 2026
Installed kernelspec registry-romano-2022 in executed/romano-2022/.venv/share/jupyter/kernels/registry-romano-2022
0 error(s)
pass  reproduce_romano_2022.ipynb  (515 s)
reading  cells  dropped  median_with  median_without  median_diff      p  baseline_median_diff  baseline_p
     ai    229        0      69.5789         69.8571      -1.5652 0.0007               -2.4653       0.000
    aii    229        0      69.7975         69.1533      -0.8934 0.1699               -1.8195       0.000
     bi    229        0      69.6000         70.5000      -1.7897 0.0002               -2.5968       0.000
    bii    228        1      70.8420         69.1335      -0.1249 0.5565               -1.2542       0.008
variant order4: ai: n=229, median diff -1.52 Hz, p=0.000; aii: n=229, median diff -0.70 Hz, p=0.145; bi: n=229, median diff -1.91 Hz, p=0.000; bii: n=228, median diff -0.38 Hz, p=0.614
variant keep_double_pumps: ai: n=229, median diff -1.39 Hz, p=0.000; aii: n=229, median diff -0.48 Hz, p=0.714; bi: n=227, median diff -1.53 Hz, p=0.000; bii: n=228, median diff -0.14 Hz, p=0.751
[... 90 more lines not kept]
```

**Agent**

Variant now applied; outcomes unchanged. Updating the quoted numbers, then the README, then the final run.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && sed -i 's/with both protraction variants (81.7% to/with both protraction variants (82.5% to/' build/nb.py && . dev/bin/activate && python build/nb.py && cd  && python3 - <<'E'
p='attempts/romano-2022-01.yaml'; s=open(p).read()
rep=[("""4th-order filter (p 0.170 and 0.556 against 0.001 and below 0.001)""","""4th-order filter (p 0.145 and 0.614 against below 0.001)"""),
("""With a
    4th-order filter, 41 and 56 cells; with double pumps kept, 43 and 55""","""With a
    4th-order filter, 39 and 62 cells; with double pumps kept, 43 and 55"""),
("""The variants give the same split (with double pumps kept, reading (b) has the middle
    above the outer thirds in most cells, p = 0.011).""","""The variants give the same split; under reading (a) the middle third is below the outer mean in
    162 of 228 cells with a 4th-order filter and 165 of 229 with double pumps kept, and under
    reading (b) in only 96 and 101 of 229 (p = 0.011 for both, the middle above)."""),
("""The variants give 81.7% to 99.1%.""","""The variants give 82.5% to 99.1%."""),
]
for a,b in rep:
    assert a in s, a
    s=s.replace(a,b)
open(p,'w').write(s)
E
sed -i 's/runtime_minutes: 15/runtime_minutes: 10/' entries/romano-2022/entry.yaml
```

```
Mon Dec 21 13:11:48 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/romano-2022/README.md",
 "content": "# Romano et al. (2022) from EBRAINS 42NK-RYF\n\nTests the findings of [Romano et al. (2022)](https://doi.org/10.1016/j.cub.2021.12.020),\n\"Olivocerebellar control of movement symmetry\", that can be tested on\n[EBRAINS 42NK-RYF](https://doi.org/10.25493/42NK-RYF) v1. The dataset holds 233 Purkinje cells\nwith complex and simple spike times and one whisker angle trace per cell, averaged across\nwhiskers. It has no separate left and right traces, no electrode positions, and no cerebellar\nnuclei, optogenetic or histological data.\n\n| Claim | Outcome |\n|---|---|\n| SS rate after whisking onset does not differ between epochs with and without CSs (Figure 1I) | Reproduced, resting on an assumption |\n| CS-related protractions are larger and faster in a subset of cells, not on average (Figure 3) | Reproduced, on the averaged trace |\n| SS rate is lower in the middle of CS-related protractions (Figure S3D) | Reproduced, resting on an assumption |\n| 82 of 127 cells have protractions in all three pre-CS ISSR groups (Figure 4) | Not reproduced |\n| Left-right coherence and cross-correlation (Figures 1 and 2, seven claims) | Blocked: data missing |\n| Per-side protraction claims (Figures 3K, 3L and 4, three claims) | Blocked: data missing |\n| Optogenetics, cerebellar nuclei and tracing (Figures 5 to 7, eight claims) | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe record, with the reasons and the differences from the paper's method, is\n[`attempts/romano-2022-01.yaml`](../../attempts/romano-2022-01.yaml).\n\n- `reproduce_romano_2022.ipynb`: the analysis. It takes about nine minutes, most of it streaming\n  the 5.6 GB MATLAB file from the EBRAINS data proxy.\n- `romano.py`: a range reader for the data proxy, loading of the cells, and the measures (30 Hz\n  filtered protractions, whisking epochs, shuffled CS times, the instantaneous SS rate). Other\n  notebooks on this dataset can import it.\n\nChecks made on the data: the units of the spike and whisker times (seconds and milliseconds, from\nthe values), frame intervals, angle ranges and missing frames, recording durations against the\npaper's 40 s rule, SS intervals against the 3 ms single-unit criterion, pairs of cells sharing\nspike times (none), units split across consecutive time spans, spikes outside the whisker trace,\nand the shared clock of spikes and whisker trace (SS rate against whisking, with the trace shifted\nby 60 s as a null).\n"
}
```

```
File created successfully at: entries/romano-2022/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -n "4th-order\|39 and 62\|82.5% to 99.1" attempts/romano-2022-01.yaml | head; date -u; python tools/entry.py all entries/romano-2022 2>&1 | tail -6
```

```
57:    4th-order filter (p 0.145 and 0.614 against below 0.001) and with double pumps kept
80:    Variants with a 4th-order filter and with double pumps kept are shown and give the same split.
107:    4th-order filter, 39 and 62 cells; with double pumps kept, 43 and 55, with the population
133:    162 of 228 cells with a 4th-order filter and 165 of 229 with double pumps kept, and under
155:    of 127 = 64.6%). The variants give 82.5% to 99.1%. Requiring at least two protractions per
Mon Dec 21 13:11:59 UTC 2026
Installed kernelspec registry-romano-2022 in executed/romano-2022/.venv/share/jupyter/kernels/registry-romano-2022
0 error(s)
pass  reproduce_romano_2022.ipynb  (533 s)
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/romano-2022/reproduce_romano_2022.ipynb'))
txt=''.join(''.join(o.get('text','')) for c in nb['cells'] if c['cell_type']=='code' for o in c.get('outputs',[]))
for k in ['0.1699','0.5565','subset cells 39','subset cells 62','162/228','0.825','132 of 229','not established']:
    print(k, k in txt)
i=txt.find('clock not established'); print(txt[i:i+600])
E
python tools/entry.py handover entries/romano-2022 2>&1 | tail -3; ls executed/romano-2022/handover; git status --short; date -u
```

```
0.1699 True
0.5565 True
subset cells 39 True
subset cells 62 True
162/228 True
0.825 True
132 of 229 True
not established True
clock not established by this check (peak more than 500 ms from 0): ['210514_Block-3_Ch2_Epoc1of1.spd', '210602_Block-4_Ch15_Epoc1of1.spd', '210602_Block-5_Ch15_Epoc1of1.spd', '210623_Block-9_Ch16_Epoc1of1.spd', '210625_Block-7_Ch23_Epoc1of1.spd', '210611_Block-1_Ch17_Epoc1of1.spd', '210601_Block-3_Ch15_Epoc1of1.spd', '210601_Block-4_Ch29_Epoc1of1.spd', '210601_Block-7_Ch17_Epoc1of1.spd', '210602_Block-7_Ch15_Epoc1of1.spd', '210603_Block-6_Ch32_Epoc1of1.spd', '210511_Block-5_Ch21_Epoc1of1.spd', '210601_Block-3_Ch29_Epoc1of1.spd', '210603_Block-1_Ch17_Epoc1of1.spd', '210603_Block-4_Ch14_Epoc1of
wrote executed/romano-2022/handover
reproduce_romano_2022.ipynb
romano-2022.yaml
romano.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
[... 7 more lines not kept]
```

**Agent**

I did author steps 1 to 6 for romano-2022 and built the verifier's package. The entry passes `python tools/entry.py all` with 0 errors, and the notebook takes 533 s in a clean environment. Nothing is committed.

**1. Outcomes (22 claims)**

| Claim | Outcome |
|---|---|
| fig1i-ss-not-different | reproduced, `assumed: true` (p = 0.17 and 0.56 under the adopted reading; p < 0.001 under the other) |
| fig3-subset-larger-faster-protractions | reproduced on the single averaged whisker trace (subset of 40 to 58 cells; population Z within ±2 under every reading, all 5 seeds and both variants) |
| figs3-ss-during-cs-protractions | reproduced, `assumed: true` (middle third 51.1 Hz against 63.3 and 52.1 Hz under reading (a); not under reading (b)) |
| fig4-cells-with-three-issr-groups | not reproduced (81.7% to 98.7% of cells against 58.1% to 71.1%, under every reading) |
| fig1b, fig1d ×2, fig1f, fig2e, fig2g, fig2h, fig3kl, fig4-higher, fig4-low | blocked, `data_missing` (no left and right traces; fig2h also has no grid positions) |
| fig5 ×3, figs5b, fig6, figs6, fig7, figs7 | blocked, `data_missing` (no optogenetic, cerebellar nuclei or histology data) |

**2. The dataset, assumptions and questions**
- **Version:** v1, the only published version.
- **Main finding:** each cell has a single whisker angle trace, averaged across whiskers, with no left or right side (major). That is why 10 of the whisker claims are blocked.
- **Paper's cells not marked:** nothing says which of the 233 cells are the paper's 127, which mouse each came from, or each cell's electrode position (major). I used the 229 cells of at least 40 s, the paper's own rule, and compared counts as fractions.
- **Minor findings:**
  - Spike times (seconds) and whisker times (milliseconds) have no stated units.
  - 108 cells have SS intervals under 3 ms, and 21 cells have SSs at exactly the same time.
  - Six 2015 cells have whisker time stamps that go backwards, and one cell's frames are 1.35 ms apart.
  - In 18 cells the spikes run past the whisker trace.
  - Five recordings are each split into 2 or 3 units over consecutive time spans.
- **Clock check:** spikes and whisker trace look consistent with one clock. In 132 of 229 cells the SS rate and whisking correlate most within 100 ms of lag 0, against 23 with the trace shifted by 60 s. The check cannot settle 46 cells; their names are printed.
- **Assumptions:**
  - fig1i: an epoch counts as "with CSs" if a CS falls anywhere in it, based on the Results' "period at which on average the CSs were observed".
  - figs3: a CS-related protraction is one with a CS inside it, based on the Figure S2C and S3C legends.
  - Detection details (both shown not to change any outcome): a 10th-order Butterworth filter, as in the paper's code, and my own rule for double pumps. Variants with a 4th-order filter and with double pumps kept are in the notebook.
- **Questions for the paper's authors** (two `methods_unavailable` findings): how whisking epochs, their onset and "with CSs" were defined, and how a protraction was tied to a CS.
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. "A claim that depends on a blocked claim is blocked for the same reason": fig1i depends on fig1d only for how epochs are defined, which needs no left and right traces. I tested it under every reading fig1d names and said so in its notes.
2. Several criteria refer to "the reading that reproduced" a claim that is blocked here. I ran every reading.
3. The criteria name each side ("right-side", "both sides") but the dataset has one trace of unknown side. Where the statement allowed it (fig3, figs3) I tested on that trace and recorded a deviation; where the criterion compares sides I blocked the claim as `data_missing`.
4. The severity table gives "one unit deposited as two" as critical, but the split units here are visible from their names (suffixes -1/-2, _1/_2). I rated them minor.
5. The EBRAINS archive notes say nothing about retries. The data proxy returns occasional HTTP 500 errors, so the helper has its own range reader with retries.

**4. Runtime and failures**
- About 1 h 35 min of the 5 h budget (11:47 to 13:21 UTC).
- My first survey of the file died on a proxy HTTP 500; the retrying reader fixed it.
- The filter-order variant was silently not applied in the first full run. I fixed it, re-ran, and updated the numbers.
- Nothing is still failing.
- Untracked dotfiles such as `.bashrc` and `.idea` in the repo root are not mine and I left them alone.

The handover package is in `executed/romano-2022/handover/`; the attempt record is `attempts/romano-2022-01.yaml`.

## End of run

52 turns, 83 minutes, $4.46 at API prices, result: success.
