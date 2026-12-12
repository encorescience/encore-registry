# cowley-2024 · claims · run 48252427588

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; head -c 3000 paper/*.txt; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-07451-8.txt",
 "offset": 8,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-07451-8.txt",
 "offset": 14,
 "limit": 40
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^## " paper/*.txt | cut -c1-150; cat papers/datasets/cowley-2024.yaml 2>/dev/null; grep -rl "000951" --include=*.yaml --include=*.json . 2>/dev/null | grep -v transcripts | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/000951.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
  if '000951' in json.dumps(x)[:200]: print(json.dumps(x,indent=1)[:3000])
"
```

```
# Whether each paper DANDI:000951 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: 000951
date: '2026-12-09'
papers:
- doi: 10.1038/s41586-024-07451-8
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names DANDI:000951 and no other dataset.
```

**Agent calls Bash**

```bash
grep -n "000951" -A15 targets/dandisets.json | head -60
```

```
4753:   "dandiset": "000951",
4754-   "name": "Dataset for Mapping model units to visual neurons reveals population code for social behavior",
4755-   "published_version": "0.240418.2218",
4756-   "asset_count": 1413,
4757-   "size_gb": 486.51,
4758-   "data_standards": [
4759-    "Neurodata Without Borders (NWB)"
4760-   ],
4761-   "species": [
4762-    "Drosophila melanogaster - Fruit fly"
4763-   ],
4764-   "approaches": [
4765-    "microscopy approach; cell population imaging",
4766-    "behavioral approach"
4767-   ],
4768-   "papers": [
```

**Agent calls Bash**

```bash
sed -n 4768,4800p targets/dandisets.json; grep -n "000951" -A10 targets/description_papers.yaml | head -30
```

```
"papers": [
    {
     "doi": "10.1038/s41586-024-07451-8",
     "title": "Mapping model units to visual neurons reveals population code for social behaviour",
     "relation": "IsDescribedBy",
     "resource_type": null,
     "preprint": false,
     "source": "description"
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "000953",
   "name": "FALCON Benchmark M2: primary motor cortex recordings in primate during finger movement",
   "published_version": null,
   "asset_count": 20,
   "size_gb": 15.92,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; awk 'NR>=55 && NR<=206 && !/^## / {print NR": "$0}' *.txt | awk -F': ' '{print}' > $TMPDIR/res.txt; python3 - <<'E'
import os
lines=open(os.environ['TMPDIR']+'/res.txt').read().split('\n')
seen=set();out=[]
for l in lines:
    n,_,t=l.partition(': ')
    if not t.strip() or t.strip()=='Source data': continue
    key=t[:200]
    if key in seen: continue
    seen.add(key); out.append(l)
open(os.environ['TMPDIR']+'/res2.txt','w').write('\n\n'.join(out))
print(sum(len(x) for x in out))
E
```

```
111558
```

**Agent calls Bash**

```bash
head -c 40000 $TMPDIR/res2.txt
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b17b814b-095a-490b-acaa-f1c35c6e20b0/tool-results/bhslex0ia.txt

Preview (first 2KB):
57: Here we compare the extent to which the 1-to-1 network better predicts frame-by-frame behavior versus other network architectures and baseline models as well as other training procedures. a . We considered different network architectures for the 1-to-1 network and compared their prediction performance to baseline models. We trained each model on control sessions only and tested on held-out test frames of control sessions. For baseline models, we considered a generalized linear model (GLM) that took as input the last 300 ms of movement history, including forward, lateral, and angular velocity (‘movement history GLM’); past song history, including Pfast, Pslow, and sine song (‘song history GLM’); as well as the male’s past visual history represented by female size, position, and rotation (‘visual history GLM’). The movement-history-GLM had good prediction of forward and lateral velocity (two leftmost plots), as expected, but failed at predicting angular velocity and song production. Its good prediction ( R 2 > 0.6 for forward velocity) stems from the fact that an animal’s forward velocity at time step t is likely similar to its forward velocity at time step t − 1 based on the physics of movement. Likewise, the song history GLM best predicted song production (three rightmost plots), as songs often occur in bouts, but failed at predicting moment-to-moment movement (three leftmost plots). Also expected was the poor prediction performance of the visual-history-GLM, whose inputs of the fictive female’s parameters likely must pass through a strong nonlinear transformation to accurately recover behavior (all orange bars are low). Next, we considered the DNN architecture of the 1-to-1 network (Fig. 1a ). We trained the 1-to-1 network on contr
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import os;t=open(os.environ['TMPDIR']+'/res2.txt').read();print(len(t.split('\n\n')))
for i,p in enumerate(t.split('\n\n')): print(i, len(p), p[:80])"
```

```
45
0 8517 57: Here we compare the extent to which the 1-to-1 network better predicts frame
1 3480 61: Assessing model predictions of mean changes in behavior. Given the mean chan
2 3411 65: Given the mean changes in behavior due to silencing (where the mean is taken
3 4094 69: Consistency in behavioral predictions across networks with different random 
4 3989 73: Deep neural networks with the same architecture and trained on the same data
5 924 79: One prediction from our simulations (Extended Data Fig. 2 ) is that the knoc
6 1834 81: Model LC responses from the 1-to-1 network match real LC neural responses. a
7 1747 85: a , We recorded LC responses using calcium imaging while a head-fixed male f
8 4767 89: Predicting real LC responses to artificial stimuli and predicting response m
9 4669 93: a . In addition to our own recordings, we further tested the 1-to-1 network’
10 1093 97: We then tested the predictions of the 1-to-1 network on more naturalistic st
11 10424 99: Real LC responses and predicted responses to stimulus sequences of a moving 
12 10321 103: a . We considered 9 different stimulus sequences in which a female varied h
13 1587 107: We further tested the predictions of the 1-to-1 network by assessing the ex
14 3497 109: Consistency in LC response predictions across networks with different rando
15 3391 113: We wondered to what extent knockout training converged to different solutio
16 412 119: We next tested how the population of 23 model LC units encodes the movement
17 2236 121: Visual features of female motion are distributed across the population of m
18 2134 125: a , Almost all model LC units responded to a fictive female changing in siz
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import os;t=open(os.environ['TMPDIR']+'/res2.txt').read().split('\n\n')
for i in [2,4,5,7,9,10]: print(t[i]);print()"
```

```
65: Given the mean changes in behavior due to silencing (where the mean is taken over the entire session, Extended Data Fig. 1 ), we wondered to what extent the knockout (KO) network predicted these overall changes versus training a dropout (DO) network, for which a randomly-chosen model LC unit was inactivated during training, and a noKO network, for which no inactivation of any model LC unit was performed during training. a . For each LC neuron type, we computed the average behavior across all held-out courtship frames in the test set (‘real data’). We then computed the mean behavior as predicted by the KO network across the same frames (‘KO network’). Each dot denotes one LC type (color dots) or control session (black dot); colors are indicated at left. Dashed lines are the best linear fit; the correlation ρ is taken across all LC types excluding the control sessions. The KO network has large ρ ’s across behavior outputs, indicating good prediction of overall changes. b . Same as in a except for the DO network; for evaluation, no model LC units were inactivated (i.e., dropout was used for regularization 36 ). Correlations were smaller for the DO network than for the KO network (compare ρ ’s between a and b ). However, for the movement variables, correlations for the DO network were only slightly smaller than those of the KO network. Because the DO network had no access to which LC type was silenced, this suggests that the statistics of visual inputs differed across LC types. For example, imagine if the DO network accurately predicted the behavior of control male flies, including that the male does not sing when the female is far away. Then, if silencing LC10a resulted in the male not being interested in courting the female, the female would be far away in most frames, and the DO network would correctly predict a decrease in song production, even though the DO network has no knowledge LC10a was silenced. Thus, DO training is an appropriate control to ask whether t
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import os;t=open(os.environ['TMPDIR']+'/res2.txt').read().split('\n\n')
for i in [12,13,15]: print(t[i]);print()"
```

```
103: a . We considered 9 different stimulus sequences in which a female varied her rotation, size, and position (three top traces for each stimulus sequence, see Methods for stimulus descriptions). We found that the 1-to-1 network’s predictions (black traces) largely predicted the responses of the real LC neurons (color traces), despite the facts that the 1-to-1 network was never given access to neural data and that we directly read out from a single model LC unit. The average of all reported noise-corrected R 2 s here is the same as that reported in Fig. 2e . We only considered stimulus sequences for which the real LC responses reliably varied across time for the stimulus sequence. To measure this, we computed the d ′ between splits of repeats (i.e., a signal-to-noise ratio across repeats) and considered any stimulus sequence with a d ′ < 1 as unreliable, removing it from our analyses (translucent traces; see Methods ). For some LC types, we detected a reliable response to only one or a few stimuli (e.g., LC15 only responded to ‘vary female position’ and ‘natural sequence’). We noticed that none of the LC neurons responded to stimulus sequences for which the fictive female’s parameters were chosen to optimize the 1-to-1 network’s output of lateral velocity (‘optimize lateral vel.’ and ‘optimize lateral vel. (fast)’, see Methods ). This may be due to the fast changes in female position which were not present in other stimulus sequences. For each stimulus and LC type, we computed a noise-corrected R 2 between the real and model predicted responses. This noise-corrected R 2 overlooks any differences in mean, standard deviation, and sign of the response, which are unidentifiable by the KO network. For visual clarity, we centered, scaled, and flipped the sign of the 1-to-1 network predictions (black traces) to match the mean, standard deviation, and sign of the LC responses (color traces) for each stimulus. We accounted for the smoothness of calcium traces by applying a
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import os;t=open(os.environ['TMPDIR']+'/res2.txt').read().split('\n\n')
for i in [16,18,19,21,22,23,24,25,27,28,30,31]: print(t[i]);print()"
```

```
119: We next tested how the population of 23 model LC units encodes the movements of the female. We found that the majority of model LC units in the 1-to-1 network responded to changes in female position, size and rotation (Fig. 3a ). Moreover, almost no model LC unit directly encoded any single visual parameter (Fig. 3b , low R 2 values for any one LC type, but high R 2 for a linear mapping of all LC types).

125: a , Almost all model LC units responded to a fictive female changing in size, position and rotation. b , Cross-validated R 2 between each primary visual parameter and model LC responses for natural stimulus sequences. Columns are sorted based on female size (top). The end column of each row (all) is the cross-validated R 2 between a linear combination (identified via ridge regression) between all model LC units and a single visual parameter. c , We characterized the tuning preferences of each model LC unit by systematically varying the three visual parameters and computing a heat map of the model LC responses. Each input sequence was static (that is, all ten frames were repeats of the same image). d , Tuning heat maps for example model LC units (see Extended Data Fig. 9 for all LC types). e , We used variance decomposition ( Methods ) to decompose the response variance V [ y ] of each model LC unit into components solely due to either female size V [ y ¯ size ] (blue), position V [ y ¯ position ] (orange) or rotation V [ y ¯ rotation ] (green) as well as interactions between these visual parameters V [ y interactions ] (black). A large fraction of response variance for a given parameter indicates that a model LC unit more strongly changes its response y to variations in this parameter relative to those in other parameters. Because the 1-to-1 network is deterministic, all response variance can be attributed to variations of the parameters (that is, there is no repeat-to-repeat variability). f , Example model LC responses to dynamic stimulus sequences in wh
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import os;t=open(os.environ['TMPDIR']+'/res2.txt').read().split('\n\n')
for i in [33,34,35,36,37,39,40,41,42,43,44]: print(t[i]);print()"
```

```
173: We inactivated each model LC unit separately and re-computed the predicted performance R 2 or 1-c. e. (cross-entropy) on held-out behavioral data from control flies (red dots). We inactivated each model LC unit by setting its activity equal to its time-averaged response; we found this approach better able to tease apart LC contributions versus setting activity to 0 (i.e., what is done during knockout training), as the latter often leads to changes in mean behavior but does not alter the moment-by-moment sensorimotor transformation (see Methods ). Inactivating any single model LC unit did not lead to a large drop in performance, consistent with our experimental findings (Extended Data Fig. 1 ). This indicates that only by inactivating multiple model LC units at the same time will we see a deficit in prediction; in other words, the behavior relies on reading out from combinations of LC types. To identify these combinations, we inactivated model LC units in a cumulative, greedy manner (black dots) and observed to what extent the responses for the remaining model LC units predict held-out behavioral data from control flies. Same format as in Fig. 4b . For each plot, model LC units on the left contribute the least to the given behavioral output; model LC units on the right contribute the most. We found that when inactivating some model LC units, performance actually increased (e.g., LC12 for sine song, bottom right). This is because LC10bc and LC12 used excitation and inhibition to cancel out some of each other’s responses—ablating one decreases performance while ablating both increases performance as both excitatory and inhibitory effects are removed via ablation. The LC neurons themselves need not be either excitatory or inhibitory; readouts by downstream neurons may rely on positively or negatively weighting the LC responses. Performance also increased by removing a number of model LC units for sine song (bottom right, LC6); this is possibly due to overfitting by
[... 20 more lines not kept]
```

**Agent**

Now the Methods.

**Agent calls Bash**

```bash
cd paper; awk 'NR>=207 && NR<=346' *.txt | cut -c1-6000
```

```
## Methods

## Flies

For all experiments, we used four- to seven-day-old virgin flies collected from density-controlled bottles seeded with eight males and eight females. Fly bottles were kept at 25 °C and 60% relative humidity. Virgin flies were housed individually and kept in behavioural incubators under a 12 h:12 h light:dark cycling; individual males were paired with a pheromone insensitive and blind (PIBL) female to encourage longer courtship sessions—see Supplementary Table 1 for more info on genotype. UAS-TNT-C was obtained from the Bloomington Stock Center. All LC split-GAL4 lines and the spGAL4 control line 33 , 49 were generously provided by M. Reiser, A. Nern and G. Rubin—see Supplementary Table 2 for more information. We note that LC10 has seven different types (LC10a–g) whose genetic lines have not all been isolated; their names come from prior cell typing based on light microscopy 12 . LC10 genetic line names have not yet been mapped to these new types identified in the connectome.

## Courtship experiments

Behavioural chambers were constructed as previously described 9 , 50 . Each recording chamber had a floor lined with white plastic mesh and equipped with 16 microphones (Extended Data Fig. 1 ). Video was recorded from above the chamber at a 60 Hz frame rate; features for behavioural tracking were extracted from the video and downsampled to 30 Hz for later analysis. Audio was recorded at 10 kHz. Flies were introduced gently into the chamber using an aspirator. Recordings were timed to be within 150 min of the behavioural incubator lights switching on to catch the morning activity peak. Recordings were stopped either after 30 min or after copulation, whichever came sooner. All flies were used; we did not use any criteria (for example, if males sang during the first 5 min of the experiment or not) to drop fly sessions from analyses. In total, behaviour was recorded and analysed from 459 pairs; the number of flies per condition were as follows:

LC ty
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; awk 'NR>=347 && NR<=466' *.txt
```

```
<persisted-output>
Output too large (45.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b17b814b-095a-490b-acaa-f1c35c6e20b0/tool-results/bmftdyy62.txt

Preview (first 2KB):
## Visual input reconstruction

To best mimic how a male fly transforms his retina’s visual input into behaviour, we desired an image-computable model (that is, one that takes as input an image rather than abstract variables determined by the experimenter, such as female size or male-to-female distance). We approximately reconstructed the male’s visual input based on pose estimation of both the male and female fly during courtship, as described in the following process. For each frame, we created a 64-pixel × 256-pixel greyscale image with a white background. Given the female rotation, size and location (see below), we placed an image patch of a greyscale fictive female (composed of ellipses that represented the head, eyes, thorax and tail of the female; no wings were included) occluding the white background. Because male flies perceive roughly 160 visual degrees on either side 53 , we removed from the image the 40 visual degrees directly behind the male, leading to images with 64 × 228 pixels. Example input images are shown in Fig. 1f , where the reconstructed female flies were coloured and on grey background for illustrative purposes. Example videos of input image sequences are present in Supplementary Videos 1 and 2 .

...
</persisted-output>
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b17b814b-095a-490b-acaa-f1c35c6e20b0/tool-results/bmftdyy62.txt",
 "offset": 1,
 "limit": 45
}
```

```
1	## Visual input reconstruction
2	
3	To best mimic how a male fly transforms his retina’s visual input into behaviour, we desired an image-computable model (that is, one that takes as input an image rather than abstract variables determined by the experimenter, such as female size or male-to-female distance). We approximately reconstructed the male’s visual input based on pose estimation of both the male and female fly during courtship, as described in the following process. For each frame, we created a 64-pixel × 256-pixel greyscale image with a white background. Given the female rotation, size and location (see below), we placed an image patch of a greyscale fictive female (composed of ellipses that represented the head, eyes, thorax and tail of the female; no wings were included) occluding the white background. Because male flies perceive roughly 160 visual degrees on either side 53 , we removed from the image the 40 visual degrees directly behind the male, leading to images with 64 × 228 pixels. Example input images are shown in Fig. 1f , where the reconstructed female flies were coloured and on grey background for illustrative purposes. Example videos of input image sequences are present in Supplementary Videos 1 and 2 .
4	
5	We computed the female’s rotation, size and location in the following way. For female rotation, we computed the angle between the direction of the male head to female body and the direction of the female’s heading. A rotation angle of 0° indicates the female is facing away from the male, ±180° indicates the female is facing towards the male, and −90° or +90° indicates the female is facing to the left or right of the male, respectively. We pre-processed a set of 360 image patches (25 × 25 pixels) that depicted a rotated female for each of 360 visual degrees. Given the computed rotation angle, we accessed the image patch corresponding to that rotation angle. For female size, we treated the female fly as a sphere (whose diameter matched the 
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b17b814b-095a-490b-acaa-f1c35c6e20b0/tool-results/bmftdyy62.txt",
 "offset": 46,
 "limit": 80
}
```

```
46	
47	Each head-fixed male fly walked on an air-supported ball and viewed a translucent projection screen placed in the right visual hemifield (matching our recording location in the right hemisphere). The flat screen was slanted 40 visual degrees from the heading direction of the fly and perpendicular to the axis along the direction between the fly’s head and the centre of the screen (with a distance of 9 cm between the 2). An LED-projector (DLP Lightcrafter LC3000-G2-PRO) with a Semrock FF01-468/SP-25-STR filter projected stimulus sequences onto the back of the screen at a frame rate of 180 fps. A neutral density filter of optical density 1.3 was added to the output of the projector to reduce light intensity. The stimulus sequences (described below) comprised a moving spot and a fictive female that varied her size, position and rotation.
48	
49	We recorded a number of sessions for each targeted LC type: LC6 (5 flies), LC11 (5 flies), LC12 (6 flies), LC15 (4 flies) and LC17 (5 flies). We imaged each glomerulus at the broadest cross-section, typically at the midpoint, given that we positioned the head of the fly to be flat (tilted down 90°, with the eyes pointing down). We hand selected regions of interest (ROIs) that encompassed the shape of the glomerulus within the 2D cross-section. We computed Δ F / F 0 for these targeted ROIs using a baseline ROI for F 0 that had no discernible response and was far from targeted ROIs. For each LC and stimulus sequence, we concatenated repeats across flies. To remove effects due to adaptation across repeats and differences among flies, we de-trended responses by taking the z -score across time for each repeat; we then scaled and re-centred each repeat’s z -scored trace by the standard deviation and mean of the response trace averaged across all the original repeats (that is, the original and denoised repeat-averaged trace had the same overall mean and standard deviation over time). To test whether an LC was responsive to a stim
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; awk 'NR>=467 && NR<=500 || NR>=559 && NR<=568 || NR>=577 && NR<=590 || NR>=599' *.txt | cut -c1-3000
```

```
## Supplementary information

Supplementary Tables

Supplementary Tables

Reporting Summary

Reporting Summary

Video of 9 stimulus sequences of a fictive female used for evaluating the 1-to-1 network’s predicted LC responses versus real LC responses (Fig. 2 and Extended Data Fig. 8 ). Each stimulus sequence lasted for 10 s (300 frames). The 9 different stimulus sequences were the following: ‘vary female size’, ‘vary female position’, ‘vary female rotation’, ‘optimize for angular velocity’, ‘optimize for forward velocity’, ‘optimize for forward velocity with fixed position’, ‘optimize for lateral velocity’, ‘optimize for lateral velocity with multiple transitions’, and ‘natural stimulus sequence’. See Methods, section ‘Two-photon calcium imaging’ for specific details.

Video of 9 stimulus sequences of a fictive female used for evaluating the 1-to-1 network’s predicted LC responses versus real LC responses (Fig. 2 and Extended Data Fig. 8 ). Each stimulus sequence lasted for 10 s (300 frames). The 9 different stimulus sequences were the following: ‘vary female size’, ‘vary female position’, ‘vary female rotation’, ‘optimize for angular velocity’, ‘optimize for forward velocity’, ‘optimize for forward velocity with fixed position’, ‘optimize for lateral velocity’, ‘optimize for lateral velocity with multiple transitions’, and ‘natural stimulus sequence’. See Methods, section ‘Two-photon calcium imaging’ for specific details.

Video of the three simple stimulus sequences used to probe model LC tuning (Fig. 3 ) and model LC contributions to behavior (Fig. 4 ). Each stimulus sequence lasted 10 s (300 frames) and varied one of the fictive female’s parameters while keeping the remaining two fixed. The three stimuli are ‘vary female size’, ‘vary female position’, and ‘vary female rotation’. See Methods, ‘Analysing model LC responses to visual input’ for specific details.

Video of the three simple stimulus sequences used to probe model LC tuning (Fig. 3 ) and model LC contr
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/murthylab/one2one-mapping && cd one2one-mapping && git log -1 --format='%H %ad' && find . -path ./.git -prune -o -type f -print | head -100 && du -sh .
```

```
211e49886f74bd954866ded2474cace72187f4a6 Fri Jan 10 14:56:24 2025 -0500
./saved_models/noKO_models/noKO_model6.weights.h5
./saved_models/noKO_models/noKO_model5.keras
./saved_models/noKO_models/noKO_model2.keras
./saved_models/noKO_models/noKO_model7.weights.h5
./saved_models/noKO_models/noKO_model4.keras
./saved_models/noKO_models/noKO_model6.keras
./saved_models/noKO_models/noKO_model1.weights.h5
./saved_models/noKO_models/noKO_model0.weights.h5
./saved_models/noKO_models/noKO_model9.weights.h5
./saved_models/noKO_models/noKO_model4.weights.h5
./saved_models/noKO_models/noKO_model7.keras
./saved_models/noKO_models/noKO_model3.keras
./saved_models/noKO_models/noKO_model5.weights.h5
./saved_models/noKO_models/noKO_model1.keras
./saved_models/noKO_models/noKO_model0.keras
./saved_models/noKO_models/noKO_model8.keras
./saved_models/noKO_models/noKO_model3.weights.h5
./saved_models/noKO_models/noKO_model8.weights.h5
./saved_models/noKO_models/noKO_model9.keras
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/one2one-mapping; cat README* 2>/dev/null | head -60; cat code/readme.txt classes/readme.txt saved_models/readme.txt stimuli/readme.txt; ls data | head; wc -l code/*.py classes/*.py
```

````
# one2one-mapping
Model weights, example stimuli, and code for the paper "One-to-one mapping between deep network units and real neurons uncovers a visual population code for social behavior".

## KO Simulations
To test knockout training with a toy problem (two-layer linear network), check out ```/code/extfig2_KO_simulations```.  This contains Python notebooks that can be run in Google colab. We show that knockout training can successfully recover the ground truth changes in behavior as well as ground truth responses!

## Getting LC responses and behavior from 1-to-1 network
Various scripts are in /code/ that show how to pass stimuli through the 1-to-1 network (KO, DO, and noKO networks are available). Also included is how to generate fictive female stimuli from the tracked joint positions of the male and female fruit flies. 

Note: Some of this code requires the tensorflow imports as well as GPU access.

## Issues/concerns
Please let us know if you have trouble running the code or have questions about the code in the "Issues" tab.

Model weights for the knockout (KO), dropout (DO), and no-knockout-trained (noKO) networks.

These models were trained on ~450 experimental sessions of natural courtship, including LC-silenced male flies.

See example code in main folder as well as class_model.py in code/ to load and use models.
X_tracks_female.npy
[... 15 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/one2one-mapping; cat code/script_inactivate_each_model_LC_unit.py code/script_get_model_LC_responses_to_simple_stim.py; grep -n "def \|LC_types\|LC4\|'LC" classes/class_model.py | head -60
```

```
import sys
sys.path.append('../classes')

import class_model
import class_stimuli

import numpy as np
import pickle

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


### MAIN SCRIPT

stimulus_tasks = ['varyposition', 'varysize', 'varyrotation']

stimulus_folder = '../stimuli/simple_seqs/'
saved_models_folder = '../saved_models/'
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/one2one-mapping; sed -n 36,130p classes/class_model.py; sed -n 160,300p classes/class_model.py
```

```
def __init__(self, save_folder='../saved_models/'):
		# intializes class, determining what type of model
		#
		# INPUT:
		#	save_folder: (string), where model is saved

		self.save_folder = save_folder

		self.num_model_LC_units = 23
		self.output_variable_names = ['forward_vel', 'lateral_vel', 'angular_vel', 'prob_pfast', 'prob_pslow', 'prob_sine']
		self.num_output_vars = 6

		self.LC_types = ['LC4', 'LC6', 'LC9', 'LC10a', 'LC10ad', 'LC10bc', 'LC10d', 'LC11', 'LC12', 'LC13', 'LC15', 'LC16', 'LC17', 'LC18', 'LC20', 'LC21', 'LC22', 'LC24', 'LC25', 'LC26', 'LC31', 'LPLC1', 'LPLC2'] 


	def make_vision_network(self):
		# document

		base_name = 'visionnet_'

[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/one2one-mapping; grep -n "def \|#" classes/class_reconstruct.py | head -60; cat code/script_reconstruct_male_visual_input_from_tracks.py | head -48; cat data/readme.txt
```

```
15:# Reconstructs an image given the tracks of female and male fruit fly
19:	def __init__(self):
25:		self.head_radius = 2/3  # hyperparameters defining size of fictive female
29:		self.image_width = 4.  # for stripes model
32:	### HELPER FUNCTIONS
34:	# helper function
35:	def resize_image(self, imgsave_filename):
36:		# resize jpg
42:	# helper function
43:	def get_X_tracks_female_relative_to_male(self, X_tracks_female, X_tracks_male):
44:		# retrieves female joint positions relative to male's head
45:		# INPUT:
46:		#	X_tracks_female: (2,3) --> (x/y,head/body/tail), joint positions of female
47:		#	X_tracks_male: (2,3) --> (x/y,head/body/tail), joint positions of female
48:		# OUTPUT:
49:		#	X_tracks_female_relative: (2,3) --> (x/y, head/body/tail), joint positions of female
50:		#		relative to male's head (e.g., female positions minus male's head position)
57:	# helper function
58:	def get_head_dir(self, X_tracks):
59:		# INPUT:
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/one2one-mapping; sed -n 55,70p classes/class_reconstruct.py; sed -n 95,160p classes/class_reconstruct.py
```

```
# helper function
	def get_head_dir(self, X_tracks):
		# INPUT:
		#	X_tracks: (2,3) positions head/body/tail, x/y
		# OUTPUT:
		#	head_dir: (2,) estimated head dir for each frame

		ihead=0; ibody=1; itail=2;
		head_dir = X_tracks[:,ihead] - X_tracks[:,ibody]
		head_dir = head_dir / (np.sqrt(np.sum(head_dir**2)) + 1e-5)

		return head_dir


		#		where -0.5 is to the left, 0.5 is to the right, {-1/1} is directly behind, 0 is in front of male

		# get angle between head_dir and pos_female
		pos = np.copy(X_tracks_female_relative_body) / (np.sqrt(np.sum(X_tracks_female_relative_body**2)) + 1e-6)

		angle_head_dir_pos_female = np.arccos(np.sum(head_dir * pos))
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "with_inputs\|with_labels\|elsewhere\|kind: \|kind:" docs/protocol.md | head -40; ls docs/
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
254:     or subjects, a claim of its own (`kind: link`) tests the link. Link
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 215,
 "limit": 160
}
```

```
215	### 1. Establish what can be tested
216	
217	Do this before any analysis.
218	
219	1. List the dataset's files and read its metadata from the archive. Open a
220	   file and list everything it holds, including every column of every table.
221	2. Work out which of the subjects, sessions, conditions and measured
222	   variables that the claims file describes are in the dataset. A dataset
223	   that names a paper may hold only part of its data. Check for recordings
224	   deposited more than once (identical traces, frame counts or annotations),
225	   report each pair, and count each recording once. Where the analysis treats
226	   a unit as the same across sessions, show that it is, or state it as an
227	   assumption and also give results per session.
228	3. Choose the version to pin. Pin the version the paper cites, as the claims
229	   file gives it. If it cites none, pin the most recent published version,
230	   unless an earlier one matches the claims file's description better. Say
231	   why in the notebook's header. If versions differ in content the analysis
232	   uses, show the difference. When the version you pin is not the newest
233	   published one, look for each problem you find in the data in the newest
234	   version too, and record which versions have it (step 5, `findings`): a
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "data: elsewhere" claims/*.yaml | head -3; grep -h -A4 "data: elsewhere" claims/*.yaml | head -30; grep -h -B2 -A3 "data: with_inputs" claims/*.yaml | head -30; grep -h "^  [a-z_]*:" claims/*.yaml | sort | uniq -c | sort -rn | head -30
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/allen-2026.yaml
  data: elsewhere
  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)
  expected:
  - quantity: Group B participants
    value: 50
--
  data: elsewhere
  where: The bead widths are in the paper's S1 Data (sheet Figure S2; under paper/ as the .s037.xlsx
    supplement); the paper deposits no bead recordings in CRCNS fly-1.
  expected:
  - quantity: smallest lateral FWHM, 20x objective
--
  data: elsewhere
  where: Two-photon data of reference 26 (Mann and colleagues); the extracted text gives no
    archive or identifier, and the reference list is missing from it.
  expected:
  - quantity: activity-related components, two-photon data
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
ls -t claims/*.yaml | head -3; head -60 $(ls -t claims/*.yaml | head -1); grep -n "^checks\|^code\|^[a-z_]*:" $(ls -t claims/*.yaml | head -3)
```

```
claims/zynudheen-2026.yaml
claims/zhuang-2025.yaml
claims/zhu-2023.yaml
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p tools/claims_check.py
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'))
c=s
print(json.dumps(s,indent=0)[:5000])"
```

```
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "Claims proposed for one target (a dataset and one of its papers)",
"description": "Draft. To be revised after the pilot.",
"type": "object",
"additionalProperties": false,
"required": [
"schema_version",
"paper",
"claims"
],
"properties": {
"schema_version": {
"const": 2
},
"dataset": {
"description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
"type": "object",
"additionalProperties": false,
"required": [
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'))
print(json.dumps(s['\$defs'],indent=0)[:3500])"
```

```
{
"expected": {
"type": "object",
"additionalProperties": false,
"required": [
"quantity",
"value"
],
"properties": {
"quantity": {
"type": "string"
},
"value": {
"type": "number"
},
"tolerance": {
"type": "number",
"minimum": 0
},
"unit": {
[... 82 more lines not kept]
```

**Agent**

The paper and code are read. Writing the claims file now.

**Agent calls Bash**

```bash
cd paper; grep -o "LC9-silenced males had the lowest[^.]*\." *.txt | head -2; grep -o "roughly 70% of all frames[^.]*\." *.txt | head -1; grep -o "yielding an average noise-corrected R 2 of approximately 0.35" *.txt | head -1; grep -o "We found that for 8 of the 10 runs[^.]*\." *.txt | head -1
```

```
LC9-silenced males had the lowest percentage of courtship frames over the entire session at 42% (consistent with its high male-to-female distance, Fig.
roughly 70% of all frames in control sessions were considered as courtship frames.
yielding an average noise-corrected R 2 of approximately 0.35
We found that for 8 of the 10 runs, KO networks outperformed DO networks (left); 5 of the 10 runs, KO networks outperformed noKO networks (right) in predicting forward velocity.
```

**Agent calls Write**

```json
{
 "file_path": "claims/cowley-2024.yaml",
 "content": "# Claims for Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), Nature,\n# \"Mapping model units to visual neurons reveals population code for social behaviour\",\n# doi:10.1038/s41586-024-07451-8, on dandiset 000951 (\"Dataset for Mapping model units to visual\n# neurons reveals population code for social behavior\"; behavioural and cell population imaging\n# data of Drosophila melanogaster).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11136655):\n# main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to 12, data and\n# code availability. The supplement read is the Supplementary Tables PDF (41586_2024_7451_MOESM1_ESM;\n# genetic lines of the silencing and imaging experiments). The figures themselves are not under\n# paper/ (no PDF of the article), so no value below is read from a figure: values shown only in a\n# figure (the R2 of Figure 1f, the correlations of Figure 1g,h and Extended Data Figure 4) have no\n# expected number. The reference list is not in the text read; references cited by number (for\n# example ref. 59 for the noise-corrected R2) are named by number.\n#\n# Code read. github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n# (2025-01-10), linked in Code availability. It holds the trained weights of the 10 knockout (KO),\n# 10 dropout (DO) and 10 no-knockout (noKO) networks (saved_models/, Keras), the network class\n# (classes/class_model.py; architecture, output order forward, lateral and angular velocity, Pfast,\n# Pslow and sine song; inactivation either to 0, \"knockout\", or to the unit's mean over the\n# sequence, \"knockout-centered\", which its comment says is the one used in Figure 4), the visual\n# input reconstruction from tracks (classes/class_reconstruct.py), the three simple stimulus\n# sequences of Figures 3f and 4d-f (stimuli/simple_seqs: vary size, vary position, vary rotation),\n# scripts that pass these through KO_model0 and inactivate each unit alone or all but one, and the\n# linear-network simulations of Extended Data Figure 2. It holds no training script, no data split,\n# no behavioural statistics, no imaging analysis (d', noise-corrected R2), no cumulative\n# inactivation procedure (CLIP) and no connectome analysis. Choices it settles, used below: the\n# scripts for Figures 3 and 4 load KO_model0, read here as the paper's \"network run 1\"; the Pslow\n# example of Figure 4e uses the vary rotation sequence (script_inactivate_each_model_LC_unit.py).\n# Where code and Methods differ: (1) initialize_model defaults to a learning rate of 1e-2, the\n# Methods give 1e-3 (only matters for retraining; Methods followed); (2) class_reconstruct.py\n# normalises female size so that 1 is 90 visual degrees (arctan(w/2/d)/pi*4), the Methods say 1 is\n# 180 visual degrees. The Methods are followed for the main result and the code's scale is a\n# variant; the released weights were fit to inputs made one of these two ways, which the paper does\n# not say.\n#\n# Data the paper used, as it reports them. (1) Courtship. 459 pairs of a male (4 to 7 days old,\n# virgin) with a pheromone-insensitive and blind (PIBL) female, in a round chamber with 16\n# microphones; video at 60 Hz, tracking downsampled to 30 Hz; audio at 10 kHz; recordings stopped at\n# 30 min or copulation; no session dropped. Males carried UAS-TNT (synaptic silencing) in one of 23\n# LC or LPLC split-GAL4 lines, or the empty split-GAL4 control: LC4 17, LC6 19, LC9 18, LC10a 13,\n# LC10ad 15, LC10bc 16, LC10d 16, LC11 14, LC12 14, LC13 17, LC15 16, LC16 19, LC17 14, LC18 14,\n# LC20 16, LC21 15, LC22 22, LC24 18, LC25 16, LC26 18, LC31 24, LPLC1 16, LPLC2 17, control 75\n# pairs. Control sessions came from two collections, 2017 and 2021. Measured variables: SLEAP joint\n# positions of both flies per frame (head, thorax, tail at least), and per frame the presence of\n# sine, Pfast and Pslow song from the song segmenter. From these the paper derives forward, lateral\n# and angular velocity of the male, the three song probabilities, male-to-female distance, and the\n# female's size, position and rotation in the male's view. (2) Blind and wild-type CSTul males\n# (Extended Data Figure 1) come from refs. 9 and 52, recorded in an 8-microphone chamber; the paper\n# does not say they are in the dandiset. (3) Two-photon imaging of GCaMP6f in head-fixed males\n# walking on a ball, single plane at 50 Hz, right hemisphere, one glomerulus per fly: LC6 5 flies,\n# LC11 5, LC12 6, LC15 4, LC17 5. Stimuli on a screen in the right visual hemifield: a 20 degree spot\n# moving left to right at 1, 2, 5, 10, 20, 40 or 80 deg/s (2 s); a looming spot, r/v 10, 20, 40 or\n# 80 ms, 80 to 180 degrees; a linearly growing spot from 10 degrees at 10, 20, 40 or 80 deg/s; and 9\n# fictive-female sequences of 10 s (vary female size, position, rotation; optimize forward, lateral,\n# angular velocity; forward velocity with fixed position; lateral velocity with multiple\n# transitions; a natural sequence), each shown 3 times in a row per block, blocks in random order,\n# usually 3 to 4 rounds, 9 or more repeats per sequence per fly. Measured variable: dF/F0 of a hand\n# drawn glomerulus ROI with a far, unresponsive baseline ROI. (4) The FlyWire connectome, public\n# release 630 (codex.flywire.ai), for Figure 5b,c. (5) The trained networks, from the code above.\n#\n# Shared methods and open details. Statistics are permutation tests with 1,000 runs, two-sided\n# and non-paired unless stated, P < 0.001 the floor (Methods, Statistical analysis). Shared open\n# details, cited by letter in the criteria:\n#   T. The test statistic of the permutation tests is not named. Readings: (a) difference of means\n#      (the legends show means); (b) difference of medians. Same for paired tests (mean of paired\n#      differences).\n#   S. The released networks were trained on all courtship frames outside a random test set (3-s\n#      windows, 15 min per LC type and control) and a control validation set; the split is not\n#      published. Readings for any \"held-out\" evaluation: (a) the released KO_model0 (and DO/noKO\n#      models) on 3-s windows drawn from courtship frames as the Methods describe, knowing most were\n#      training frames for these weights; (b) networks retrained as the Methods describe on a new\n#      split, evaluated on that split's test set. The notes say which was run.\n#   C. Courtship frames (Methods, Courtship experiments). A frame counts when, in the 20-s window\n#      centred on it, any one holds: mean thorax-to-thorax distance below 5 mm; song (any of sine,\n#      Pfast, Pslow) in more than 0.1 of frames; mean angle of the female from the male's heading,\n#      taken at the male's head, no more than 45 degrees; mean speed of the male towards the female\n#      at least 4.5 mm/s. Open: whether the angle is averaged as absolute values (a) or signed then\n#      made absolute (b); \"towards the female\" read as the male's velocity projected on the unit\n#      vector from male to female.\n#   R. Run numbering. The paper's \"network run 1\" is read as KO_model0 (with DO_model0 and\n#      noKO_model0 as its pairs), as the code's figure scripts load it; runs 1 to 10 are models 0\n#      to 9.\nschema_version: 2\npaper: doi:10.1038/s41586-024-07451-8\nclaims:\n- id: methods-courtship-sessions\n  statement: >-\n    Courtship was recorded and analysed from 459 male-female pairs, 75 control pairs and 13 to 24\n    pairs for each of 23 silenced LC types, with no session dropped.\n  source: Methods, Courtship experiments, paragraph 1 and the table that follows\n  quote: >-\n    All flies were used; we did not use any criteria ... to drop fly sessions from analyses. In\n    total, behaviour was recorded and analysed from 459 pairs\n  expected:\n  - quantity: courtship sessions in total\n    value: 459\n    tolerance: 0\n  - quantity: control sessions\n    value: 75\n    tolerance: 0\n  criterion: >-\n    Count courtship sessions by genotype (the 23 LC lines and the control). Reproduced when the\n    total is 459 and every per-type count matches the Methods table (LC4 17, LC6 19, LC9 18, LC10a\n    13, LC10ad 15, LC10bc 16, LC10d 16, LC11 14, LC12 14, LC13 17, LC15 16, LC16 19, LC17 14, LC18\n    14, LC20 16, LC21 15, LC22 22, LC24 18, LC25 16, LC26 18, LC31 24, LPLC1 16, LPLC2 17, control\n    75); partially reproduced when the total is within 10% and at least 20 of the 24 counts match.\n    The LC31 count pools the two LC31 lines of Supplementary Table 1.\n- id: methods-courtship-frames\n  statement: >-\n    About 70% of all frames in control sessions are courtship frames; LC9-silenced males have the\n    lowest share, 42%, and the average over LC types is about 70%.\n  source: Methods, Courtship experiments, paragraph after the four criteria\n  quote: >-\n    roughly 70% of all frames in control sessions were considered as courtship frames ...\n    LC9-silenced males had the lowest percentage of courtship frames over the entire session at 42%\n    ... the average across LC types was roughly 70% and similar to that of control sessions\n  expected:\n  - quantity: share of courtship frames, control sessions\n    value: 70\n    tolerance: 7\n    unit: percent\n  - quantity: share of courtship frames, LC9 sessions\n    value: 42\n    tolerance: 4.2\n    unit: percent\n  - quantity: share of courtship frames, average over LC types\n    value: 70\n    tolerance: 7\n    unit: percent\n  criterion: >-\n    Courtship frames as in shared detail C, on the 30 Hz tracks. The share is pooled frames over\n    sessions of a type (reading a) or the mean of per-session shares (reading b); the readings of\n    C and of the pooling are all run, and the claim holds when one reading puts all three values\n    within tolerance and LC9 has the lowest share of the 23 LC types.\n- id: fig1e-distance-changes\n  statement: >-\n    Silencing LC10a or LC9 increases the session-averaged male-to-female distance (failures to\n    initiate chasing), while silencing LC6 or LC26 decreases it (stronger, more persistent\n    chasing).\n  source: Results, A deep network model of vision to behaviour, paragraph 3; Figure 1e (top) and\n    Extended Data Figure 1c\n  quote: >-\n    we found that silencing LC10a neurons resulted in failures to initiate chasing, as\n    male-to-female distances remained large over time ... we found similar results with silencing\n    LC9 ... silencing LC6 and LC26 neurons resulted in stronger and more persistent chasing, as\n    male-to-female distances remained small over time\n  statistics:\n  - test: permutation test, two-sided, against control sessions\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg false discovery rate\n    n: more than 12 sessions per LC type\n  criterion: >-\n    Per session, the mean over all frames of the thorax-to-thorax distance (Extended Data Figure 1c,\n    \"averaged across the entire session\"; thorax as in the Methods' courtship-frame criterion; the\n    head-to-head distance is a variant). Each LC type against the 75 control sessions by a\n    two-sided non-paired permutation test with 1,000 runs (statistic per shared detail T),\n    Benjamini-Hochberg at alpha 0.05 over the 23 LC types. Reproduced when LC10a and LC9 are\n    significantly above control and LC6 and LC26 significantly below; partially reproduced when\n    three of the four are significant in the stated direction and the fourth has the stated sign.\n    The list of other significant types is reported.\n- id: extfig1c-distance-values\n  statement: >-\n    Relative to control, the mean male-to-female distance rises by 1.03 mm when LC10a is silenced\n    and falls by 2.15 mm when LC6 is silenced, the largest changes among LC types.\n  source: Extended Data Figure 1c legend\n  quote: >-\n    the largest change between an LC type and control (for LC10a, an average of +1.03 mm; for LC6,\n    −2.15 mm)\n  depends_on:\n  - fig1e-distance-changes\n  expected:\n  - quantity: LC10a minus control, mean session distance\n    value: 1.03\n    tolerance: 0.103\n    unit: mm\n  - quantity: LC6 minus control, mean session distance\n    value: -2.15\n    tolerance: 0.215\n    unit: mm\n  criterion: >-\n    Session distances as in fig1e-distance-changes; the change is the mean over sessions of the\n    type minus the mean over control sessions. Reproduced when both values are within tolerance\n    and they are the largest increase and the largest decrease among the 23 LC types.\n- id: extfig1c-blind-larger\n  statement: >-\n    Blinding increases the male-to-female distance by 4.80 mm in CSTul males, far more than\n    silencing any single LC type changes it.\n  source: Extended Data Figure 1c legend; Extended Data Figure 1 legend, first sentence\n  quote: >-\n    the change in male-female distance between control and blind flies (an average of +4.80 mm) was\n    substantially larger than the largest change between an LC type and control\n  statistics:\n  - about: blind against control CSTul males\n    test: permutation test\n    p: 0.05\n    p_relation: \"<\"\n    n: at least 15 sessions per group\n  data: elsewhere\n  where: >-\n    CSTul control and blind male sessions of refs. 9 and 52 (8-microphone chamber); the text read\n    gives no archive or identifier, and the reference list is not in it\n  depends_on:\n  - extfig1c-distance-values\n  expected:\n  - quantity: blind minus control CSTul, mean session distance\n    value: 4.8\n    tolerance: 0.48\n    unit: mm\n  criterion: >-\n    Session distances as in fig1e-distance-changes, on the CSTul sessions. Reproduced when the\n    blind minus control difference is within tolerance, significant by a two-sided permutation\n    test (1,000 runs), and larger in magnitude than every LC-type change of extfig1c-distance-values.\n- id: fig1e-sine-proportion\n  statement: >-\n    Silencing LC4, LC6, LC11, LPLC1, LPLC2 or LC10bc significantly increases the proportion of song\n    that is sine song.\n  source: Results, A deep network model of vision to behaviour, paragraph 3; Figure 1e (bottom) and\n    Extended Data Figure 1d\n  quote: >-\n    We observed a large number of LC types (LC4, LC6, LC11, LPLC1, LPLC2 and LC10bc) that, after\n    silencing, significantly increased the amount of sine song relative to pulse song\n  statistics:\n  - test: permutation test, two-sided, against control sessions\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg false discovery rate\n    n: more than 12 sessions per LC type\n  criterion: >-\n    Per session, the proportion of sine song given song production (Extended Data Figure 1d). The\n    paper does not fix the ratio. Readings: (a) sine frames over frames with any song; (b) sine\n    frames over sine plus Pfast plus Pslow frames. Over the whole session. Each LC type against\n    control by a two-sided permutation test (1,000 runs, statistic per shared detail T),\n    Benjamini-Hochberg at alpha 0.05 over the 23 types. Reproduced when, under one reading, all six\n    types are significantly above control; partially reproduced when four or five are. Other\n    significant types are reported.\n- id: extfig1f-lc10a-lc9-less-song\n  statement: >-\n    Silencing LC10a or LC9 tends to reduce production of all three song types.\n  source: Extended Data Figure 1f and its legend\n  quote: >-\n    Both LC types tend towards a reduction in song production for all three song types\n  criterion: >-\n    Per session, the fraction of frames with sine, Pfast and Pslow song (Extended Data Figure 1f).\n    Reproduced when, for both LC10a and LC9, the mean over sessions is below the control mean for\n    all three song types (six comparisons); partially reproduced for four or five. No test is\n    required (\"tend towards\"); two-sided permutation tests are reported.\n- id: extfig1b-female-in-front\n  statement: >-\n    Silencing LC9, LC10a, LC10ad or LC21 noticeably decreases the time the female spends in front\n    of the male, though no single silenced type abolishes chasing.\n  source: Extended Data Figure 1b legend\n  quote: >-\n    Silencing any single LC neuron type did not extinguish courtship chasing ... silencing some LC\n    types did lead to a noticeable decrease in the amount of time females were positioned in front\n    of the male versus control sessions (e.g., compare LC9, LC10a, LC10ad, and LC21 to control)\n  criterion: >-\n    \"In front\" is not defined. Readings: (a) female position within 45 degrees of the male's\n    heading, taken at the male's head (the angle used for courtship frames, Methods); (b) female\n    position (Methods, Visual input reconstruction) between -0.25 and 0.25, the central 90 degrees.\n    Per session, the fraction of frames with the female in front. Reproduced when, under one\n    reading, the mean fraction for each of LC9, LC10a, LC10ad and LC21 is below the control mean;\n    the two-sided permutation test of each against control is reported. The heat maps are density\n    of female position in the male's egocentric frame, multiple sessions pooled.\n- id: extfig1g-control-years\n  statement: >-\n    Control sessions from 2017 and 2021 do not differ in movement and song statistics, except for\n    Pfast song.\n  source: Extended Data Figure 1g legend\n  quote: >-\n    found no significant difference between them across the movement and song statistics (n.s.\n    denotes p > 0.05, permutation test) except for Pfast song (asterisk, p < 0.05, permutation\n    test, n > 10)\n  statistics:\n  - about: 2017 against 2021 controls, movement and song statistics other than Pfast\n    test: permutation test\n    p: 0.05\n    p_relation: \">\"\n  - about: 2017 against 2021 controls, Pfast song\n    test: permutation test\n    p: 0.05\n    p_relation: \"<\"\n    n: more than 10 sessions per group\n  criterion: >-\n    A claim of absence for all but Pfast. Per session, the measures of Extended Data Figure 1c-f:\n    mean distance, mean forward velocity, mean absolute lateral velocity, mean absolute angular\n    velocity, and the probabilities of sine, Pfast and Pslow song (the proportion of sine song of\n    Figure 1e is a variant). The year of each control session is taken from the dataset's session\n    dates. Two-sided permutation test (1,000 runs, statistic per shared detail T), uncorrected as\n    the legend gives no correction. Reproduced when Pfast differs at p < 0.05 and no other measure\n    does; partially reproduced when Pfast differs and one other measure does; not reproduced\n    otherwise. Effect sizes are given for every measure.\n- id: fig1f-behaviour-prediction\n  statement: >-\n    The 1-to-1 (KO) network predicts the male's frame-by-frame behaviour from his reconstructed\n    visual input on held-out courtship frames, with R2 of about 0.5 for forward velocity and about\n    0.15 for lateral and angular velocity.\n  source: Figure 1f; Extended Data Figure 3c legend\n  quote: >-\n    We note that R 2 values for movement (left column, R 2 ≈ 0.5 for forward velocity, R 2 ≈ 0.15\n    for lateral and angular velocity) were not close to 1\n  data: with_inputs\n  expected:\n  - quantity: R2, forward velocity\n    value: 0.5\n    tolerance: 0.05\n  - quantity: R2, lateral velocity\n    value: 0.15\n    tolerance: 0.015\n  - quantity: R2, angular velocity\n    value: 0.15\n    tolerance: 0.015\n  criterion: >-\n    Inputs from the dataset's tracks through the paper's reconstruction (Methods, Visual input\n    reconstruction; classes/class_reconstruct.py; the size scale per the opening comment), 10\n    most recent frames at 30 Hz, courtship frames per shared detail C, the network of shared\n    detail R and frames per shared detail S. Outputs as in Methods, Courtship experiments (forward\n    velocity projected on the thorax-to-head axis, lateral velocity rightward positive, angular\n    velocity rightward positive), z-scored on control data as in training or converted back with\n    the code's constants. R2 is the coefficient of determination, over test frames of all LC types\n    and control (Extended Data Figure 3c pools 459 sessions) and, as a variant, over control frames\n    only (Figure 1f). The \"approximately\" values carry the 10% tolerance. Reproduced when all three\n    are within tolerance under one reading; partially reproduced when forward velocity is.\n- id: fig1gh-mean-change-prediction\n  statement: >-\n    Across the 23 silenced LC types the KO network's predicted mean behaviour correlates\n    significantly with the real mean, for forward velocity and for sine song among others.\n  source: Figure 1g,h and legend; Extended Data Figure 4a\n  quote: >-\n    The 1-to-1 network also reliably predicts overall mean changes in behaviour across males with\n    different silenced LC neuron types, such as forward velocity ( g ) and sine song ( h ).\n    Correlation ρ values were significant ( P < 0.002, permutation test; n = 23)\n  statistics:\n  - test: permutation test of the correlation\n    p: 0.002\n    p_relation: \"<\"\n    n: 23 LC types\n  data: with_inputs\n  criterion: >-\n    Per LC type, the mean over its held-out courtship frames of the real behaviour and of the KO\n    network's prediction with that type's unit knocked out (set to 0, as in training); control\n    frames with no unit knocked out are plotted but left out of the correlation (Extended Data\n    Figure 4a). Frames per shared detail S, network per R. Pearson correlation across the 23 types\n    (the paper writes rho without naming it; Spearman is a variant), significance by permuting the\n    pairing of types (1,000 runs here; the paper's P < 0.002 implies at least 500). Reproduced when\n    forward velocity and sine song each have rho > 0 with p < 0.002 (or p < 0.001 at 1,000 runs);\n    partially reproduced when one does. The other four outputs are reported.\n- id: extfig4d-ko-beats-do-nok-means\n  statement: >-\n    Over 10 training runs, the KO networks predict mean behavioural changes across LC types better\n    than DO and noKO networks for each of the six behavioural outputs.\n  source: Extended Data Figure 4d legend\n  quote: >-\n    For each of the six behavioral outputs, we found that the KO network predicted the changes in\n    behavior across LC types better than the predicted changes for the DO and noKO networks\n  statistics:\n  - test: paired, one-tailed permutation test\n    p: 0.05\n    p_relation: \"<\"\n    n: 10 networks\n  data: with_inputs\n  depends_on:\n  - fig1gh-mean-change-prediction\n  criterion: >-\n    The correlation of fig1gh-mean-change-prediction for each of the 10 KO, DO and noKO saved\n    models; DO and noKO evaluated with no unit inactivated (Extended Data Figure 4b). For each\n    output, a paired one-sided permutation test (1,000 runs, mean of paired differences) of KO\n    against DO and of KO against noKO across the 10 runs. Reproduced when KO is significantly\n    greater than both for all six outputs; partially reproduced for three to five outputs.\n- id: extfig3d-ko-vs-do-nok-runs\n  statement: >-\n    In predicting forward velocity across LC types, KO networks outperform DO networks in 8 of 10\n    training runs and noKO networks in 5 of 10.\n  source: Extended Data Figure 3d legend\n  quote: >-\n    We found that for 8 of the 10 runs, KO networks outperformed DO networks (left); 5 of the 10\n    runs, KO networks outperformed noKO networks (right) in predicting forward velocity\n  statistics:\n  - test: paired, one-sided permutation test, per run\n    p: 0.05\n    p_relation: \"<\"\n    n: 23 LC types\n  data: with_inputs\n  expected:\n  - quantity: runs with KO above DO\n    value: 8\n    tolerance: 1\n  - quantity: runs with KO above noKO\n    value: 5\n    tolerance: 1\n  criterion: >-\n    Per run (models 0 to 9) and LC type, the R2 of forward velocity on that type's held-out frames\n    (shared detail S), the KO model with the type's unit knocked out, DO and noKO with none.\n    \"Outperformed\" read as a significant paired one-sided permutation test across the 23 types\n    (the legend's asterisk), 1,000 runs. The tolerance of one run is chosen here for counts out of\n    10. Reproduced when both counts are within tolerance.\n- id: methods-imaging-flies\n  statement: >-\n    Calcium responses were recorded from LC6 in 5 flies, LC11 in 5, LC12 in 6, LC15 in 4 and LC17\n    in 5.\n  source: Methods, Two-photon calcium imaging, paragraph 3\n  quote: >-\n    We recorded a number of sessions for each targeted LC type: LC6 (5 flies), LC11 (5 flies), LC12\n    (6 flies), LC15 (4 flies) and LC17 (5 flies)\n  expected:\n  - quantity: imaged flies, total\n    value: 25\n    tolerance: 0\n  criterion: >-\n    Count imaged males by LC type. Reproduced when all five counts match; partially reproduced when\n    the total is within 10%.\n- id: extfig8a-reliable-combinations\n  statement: >-\n    Of the 45 combinations of LC type and fictive-female stimulus sequence, 27 give a reliable\n    response (d' > 1); every LC type responds reliably to varying female position, none to the two\n    sequences optimised for lateral velocity, and LC15 only to varying female position and the\n    natural sequence.\n  source: Methods, Two-photon calcium imaging, paragraph 3; Extended Data Figure 8a legend\n  quote: >-\n    After this procedure, a total of 27 combinations of stimulus sequence and LC type out of a\n    possible 45 combinations remained\n  expected:\n  - quantity: reliable LC type and sequence combinations\n    value: 27\n    tolerance: 2.7\n  criterion: >-\n    As the Methods describe. dF/F0 of the glomerulus ROI; repeats of each sequence pooled across\n    flies; each repeat z-scored over time, then rescaled to the mean and standard deviation of the\n    repeat-averaged trace. Per combination, 50 random splits of the repeats into two equal halves,\n    R2 as the squared Pearson correlation of the two half-averages; a null of 50 splits drawn from\n    the repeats of all sequences of that LC type, each repeat randomly reversed in time or flipped\n    in sign; d' = (mean of actual R2 minus mean of null R2) / sqrt of the average of the two\n    variances (the usual sensitivity index, ref. 58); reliable when d' > 1. Open: with an odd\n    number of repeats one is left out at random (a) or the halves differ by one (b); whether the\n    null for a sequence draws from all sequences' repeats including its own (as written) or only\n    others (variant). Reproduced when, under one reading, the count is within tolerance, vary\n    female position is reliable for all five types, the two lateral-velocity sequences for none,\n    and LC15 for exactly vary female position and the natural sequence; partially reproduced when\n    the count is within tolerance and two of the three patterns hold.\n  depends_on:\n  - methods-imaging-flies\n- id: fig2-artificial-responses\n  statement: >-\n    Real LC6 responds more to a looming spot than to a moving spot or a linearly growing spot, and\n    real LC11 responds to a small moving spot and is suppressed by loom and linear growth; the\n    1-to-1 network predicts these selectivities.\n  source: Extended Data Figure 7c legend; Figure 2b,c,f\n  quote: >-\n    For LC6, the 1-to-1 network correctly predicts a larger response to loom than responses to a\n    moving spot and a spot varying its size linearly ... For LC11, the model accurately identifies\n    LC11’s object selectivity (‘moving spot’) and suppression to loom and linear size\n  criterion: >-\n    Real responses: per fly and stimulus, dF/F0 averaged over repeats, then the peak (reading a) or\n    the mean over the stimulus period (reading b) of the trace minus the 400-ms grey pre-stimulus\n    baseline, averaged over the stimulus parameters (speeds, r/v values) and flies. Reproduced\n    (data part) when, under one reading, LC6 loom exceeds LC6 moving spot and linear size, LC11\n    moving spot is positive, and LC11 loom and linear size are below baseline. The model part\n    (KO_model0, fictive female facing away matched in size and position to the spot, adaptation\n    decay of 0.1 for repeated frames, unsmoothed unit output, Methods, Predicting real neural\n    responses) is reported with the same comparisons and is needed for \"reproduced\"; data part\n    alone gives partially reproduced.\n  data: with_inputs\n  depends_on:\n  - methods-imaging-flies\n- id: fig2e-noise-corrected-r2\n  statement: >-\n    Reading out a single pre-specified model LC unit, the 1-to-1 network predicts real LC responses\n    to fictive-female sequences with an average noise-corrected R2 of about 0.35, without ever\n    seeing neural data.\n  source: Results, Comparing real and model neural activity, paragraph 2; Figure 2d,e\n  quote: >-\n    found reliable matches between real LC responses and their corresponding model LC responses\n    ... yielding an average noise-corrected R 2 of approximately 0.35\n  data: with_inputs\n  depends_on:\n  - extfig8a-reliable-combinations\n  expected:\n  - quantity: mean noise-corrected R2 over reliable combinations, KO network run 1\n    value: 0.35\n    tolerance: 0.035\n  criterion: >-\n    Over the 27 reliable combinations of extfig8a-reliable-combinations (or those this attempt\n    finds), the model response is the output of the KO_model0 unit of the same LC type to the same\n    sequence on a white background, smoothed by a causal linear filter over the 10 past frames\n    with a fitted relu offset, both fit to the real repeat-averaged response (Methods, Predicting\n    real neural responses; fit in sample, as written). Noise-corrected R2 by the estimator of ref.\n    59 (not named in the text read; to be taken from the paper's reference list), which ignores\n    mean, scale and sign. Open: the fitting objective (least squares on z-scored traces, reading\n    a, or on raw dF/F0, reading b). The stimulus parameters per frame come from the dataset or the\n    paper's code; the notes say which. Reproduced when the mean is within tolerance under one\n    reading.\n- id: fig2e-ko-beats-other-networks\n  statement: >-\n    The KO network predicts real LC responses better than networks of the same architecture\n    trained with dropout or without knockout, and these beat an untrained network.\n  source: Figure 2e legend; Results, Comparing real and model neural activity, paragraph 2\n  quote: >-\n    The knockout network outperformed all other networks (* P < 0.05, paired, one-sided permutation\n    test; n = 27)\n  statistics:\n  - test: paired, one-sided permutation test\n    p: 0.05\n    p_relation: \"<\"\n    n: 27 LC type and stimulus pairs\n  data: with_inputs\n  depends_on:\n  - fig2e-noise-corrected-r2\n  criterion: >-\n    The noise-corrected R2 of fig2e-noise-corrected-r2 for run 1 of KO, DO, noKO and an untrained\n    network (same initialisation as run 1, which the repository does not hold; a fresh Keras\n    default initialisation is used and said to be one), each with its own fitted filter. Paired\n    one-sided permutation test (1,000 runs, mean of paired differences) of KO against each.\n    Reproduced when KO beats all three at p < 0.05; partially reproduced when it beats two. That\n    DO and noKO exceed untrained is reported.\n- id: extfig8b-all-runs\n  statement: >-\n    Combining all ten training runs, KO networks predict real LC responses significantly better\n    than DO, noKO and untrained networks.\n  source: Extended Data Figure 8b legend\n  quote: >-\n    combining across all runs, the KO network performed significantly better (‘all runs’, p < 0.002\n    for comparisons between KO and other networks, paired, one-sided permutation test, n = 270)\n  statistics:\n  - test: paired, one-sided permutation test\n    p: 0.002\n    p_relation: \"<\"\n    n: 270 (27 combinations by 10 runs)\n  data: with_inputs\n  depends_on:\n  - fig2e-ko-beats-other-networks\n  criterion: >-\n    As fig2e-ko-beats-other-networks for models 0 to 9 of each kind, pooled to 270 pairs. Reproduced\n    when KO beats DO and noKO at p < 0.002 (p < 0.001 at 1,000 permutations is the floor; 1,000\n    runs give p at or below 0.001 when no permutation reaches the observed value); untrained\n    networks of ten fresh initialisations are a variant.\n- id: extfig8d-linear-mapping\n  statement: >-\n    Fitting a cross-validated linear mapping from all 23 model LC units to each real LC type raises\n    the noise-corrected R2 to about 0.65, and with this mapping KO, DO and noKO networks perform\n    similarly.\n  source: Results, Comparing real and model neural activity, paragraph 3; Extended Data Figure 8c,d\n  quote: >-\n    We found that held-out prediction improved to a noise-corrected R 2 of approximately 0.65\n  data: with_inputs\n  depends_on:\n  - fig2e-noise-corrected-r2\n  expected:\n  - quantity: mean cross-validated noise-corrected R2, KO run 1, linear mapping\n    value: 0.65\n    tolerance: 0.065\n  criterion: >-\n    Per reliable combination, ridge regression from the 23 KO_model0 unit responses to the real\n    response, 4 folds, each training on a random 75% of time points and predicting the held-out\n    25%, predictions concatenated, then the noise-corrected R2 as in fig2e-noise-corrected-r2\n    (Extended Data Figure 8c). Open: the ridge penalty (readings: chosen by inner cross-validation\n    on the training time points, a; a fixed small penalty, alpha 1 on z-scored responses, b) and\n    whether the causal smoothing filter is applied first (not said; with and without). Reproduced\n    when the KO mean is within tolerance under one reading; the DO and noKO means are reported and\n    \"similar\" holds when each is within 0.1 of KO.\n- id: extfig6d-neural-consistency\n  statement: >-\n    Across ten training runs, model LC responses of KO networks are more consistent than those of\n    DO and noKO networks for the vary size, position and rotation sequences.\n  source: Extended Data Figure 6d,e legend\n  quote: >-\n    We computed the mean correlation (dots) across all 45 pairs of networks and found that the KO\n    networks had significantly larger mean correlations than DO networks\n  statistics:\n  - test: paired, one-sided permutation test\n    p: 0.05\n    p_relation: \"<\"\n    n: 45 pairs of networks\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (saved_models, stimuli/simple_seqs)\n  criterion: >-\n    For each LC unit and each of the three simple sequences, unit responses of the 10 runs z-scored\n    and sign-flipped to maximise the mean correlation (Extended Data Figure 6a); Pearson correlation\n    over time for all 45 pairs of runs, averaged. Paired one-sided permutation tests (1,000 runs) of\n    KO against DO and against noKO across the 45 pairs. Open: whether the panel d statistic is per\n    LC unit then averaged over units (reading a) or per unit (reading b, each unit a test).\n    Reproduced when, under one reading, KO exceeds both DO and noKO significantly for all three\n    sequences; partially reproduced for one or two.\n- id: extfig5c-behaviour-consistency\n  statement: >-\n    Across ten training runs, KO networks agree more than DO and noKO networks on how inactivating\n    each LC unit changes behaviour, for all three simple sequences and six outputs.\n  source: Extended Data Figure 5c legend\n  quote: >-\n    The KO networks had significantly larger mean pairwise correlations (asterisk denotes p < 0.05,\n    paired permutation test, n = 45) than those for the DO and noKO networks\n  statistics:\n  - test: paired permutation test\n    p: 0.05\n    p_relation: \"<\"\n    n: 45 pairs of networks\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (saved_models, stimuli/simple_seqs)\n  criterion: >-\n    Per network, sequence, output and LC unit, the time-averaged residual between the output with\n    that unit inactivated and the output with none (Extended Data Figure 5a). Inactivation is to\n    0 (reading a, as in knockout training) or to the unit's mean (reading b, the code's\n    \"knockout-centered\"); the legend does not say. Correlation across the 23 units of the residuals\n    between two runs, for all 45 pairs; two-sided paired permutation test (1,000 runs) of KO against\n    DO and noKO. Reproduced when, under one reading, KO is significantly higher than both for all\n    18 sequence-output pairs; partially reproduced for at least 12.\n- id: fig3a-units-respond\n  statement: >-\n    Most of the 23 model LC units respond to changes in female position, size and rotation.\n  source: Results, Visual feature encoding of the model LC units, paragraph 1; Figure 3a\n  quote: >-\n    We found that the majority of model LC units in the 1-to-1 network responded to changes in\n    female position, size and rotation\n  data: with_inputs\n  criterion: >-\n    KO_model0 unit responses to natural sequences from control courtship sessions (Figure 3a,b),\n    reconstructed from the dataset's tracks. \"Responds\" read as a cross-validated R2 above 0.05 for\n    the parameter (reading a, chosen here), or a nonzero response variance over the sequence\n    (reading b). Reproduced when, under one reading, more than 11 of 23 units respond to each of the\n    three parameters.\n- id: fig3b-no-single-unit-code\n  statement: >-\n    Almost no single model LC unit encodes any one visual parameter of the female, but a linear\n    combination of all units does.\n  source: Results, Visual feature encoding of the model LC units, paragraph 1; Figure 3b legend\n  quote: >-\n    almost no model LC unit directly encoded any single visual parameter (Fig. 3b , low R 2 values\n    for any one LC type, but high R 2 for a linear mapping of all LC types)\n  data: with_inputs\n  criterion: >-\n    Natural sequences from control sessions passed through KO_model0. Per unit and parameter,\n    cross-validated R2 of a linear fit of the parameter from the unit's response; position and\n    rotation as [cos(x), sin(x)] with the larger of the two R2 kept (Methods, Analysing model LC\n    responses); the \"all\" column a ridge regression from all 23 units. Open: which frames (control\n    test frames, reading a, per shared detail S; all control courtship frames, reading b), the folds\n    (10 contiguous blocks, chosen here) and the ridge penalty (inner cross-validation). Reproduced\n    when, for each parameter, the all-unit R2 exceeds every single-unit R2 and is above 0.30, and\n    no more than a quarter of the 69 unit-parameter R2 values exceed 0.30 (the cut of Figure 5a; the\n    quarter is chosen here for \"almost no\").\n- id: fig3e-variance-decomposition\n  statement: >-\n    In tuning maps over static female size, position and rotation, most model LC units encode\n    position, about half encode size, rotation is weakly encoded, and nonlinear interactions carry\n    on average about 25% of each unit's response variance.\n  source: Results, Visual feature encoding of the model LC units, paragraph 3; Figure 3e\n  quote: >-\n    Most model LC units encoded changes in female position (Fig. 3e , orange bars), roughly half\n    encoded female size (Fig. 3e , blue bars), and female rotation was weakly encoded ... almost all\n    model LC units encoded some nonlinear interaction among the three visual parameters (Fig. 3e ,\n    black bars; on average around 25% of the response variance for each model LC unit)\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (saved_models/KO_models/KO_model0, classes/class_stimuli.py, data/stripes360deg)\n  expected:\n  - quantity: mean interaction share of response variance over the 23 units\n    value: 25\n    tolerance: 2.5\n    unit: percent\n  criterion: >-\n    KO_model0 on 125,000 static sequences (10 identical frames): size 50 values from 0.3 to 1.1,\n    position 50 values from -1 to 1, rotation 50 values from -180 to 180 degrees (Methods). Marginal\n    variance of each parameter is the variance over its 50 values of the response averaged over the\n    other two; interaction share is the total variance minus the three marginals, over the total.\n    Images drawn with the repository's patches; size scale per the opening comment (code scale as\n    variant). \"Encodes\" is not thresholded in the paper; read as a marginal share of at least 0.1\n    (a) or 0.2 (b), chosen here. Reproduced when, under one reading, the mean interaction share is\n    within tolerance, more than 11 units encode position, 8 to 15 encode size (chosen for \"roughly\n    half\"), and the mean rotation share is below the mean position and size shares.\n- id: fig3d-tuning-examples\n  statement: >-\n    Model LC31 is driven by a female in front of the male regardless of her size and rotation,\n    LPLC2 by large female sizes, and LC10a by a female in front only when she is close and facing\n    away.\n  source: Results, Visual feature encoding of the model LC units, paragraph 2; Figure 3d\n  quote: >-\n    Some model LC units, such as LC31, were driven by the position of the female (in front of the\n    male), independent of female size and rotation ... whereas other model LC units, such as LPLC2,\n    were driven by large female sizes ... Model LC10a was driven by female position (in front of the\n    male), consistent with prior work 11 , 23 , but we found this was only true for conditions in\n    which he is close and directly behind her\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (saved_models/KO_models/KO_model0)\n  depends_on:\n  - fig3e-variance-decomposition\n  criterion: >-\n    On the tuning maps of fig3e-variance-decomposition. LC31 holds when its position marginal peaks\n    within |position| < 0.25 and its position share exceeds its size, rotation and interaction\n    shares. LPLC2 holds when its size marginal rises with size (Spearman rho > 0.8 over the 50\n    sizes) and its size share exceeds its position and rotation shares. LC10a holds when the\n    position tuning (response at |position| < 0.25 minus the mean over all positions) is larger at\n    the top fifth of sizes than at the bottom fifth, and larger at |rotation| < 45 degrees (facing\n    away) than at |rotation| > 135 degrees. These thresholds are chosen here; the paper shows heat\n    maps. Reproduced when all three hold; partially reproduced for two.\n- id: fig3g-size-encoders\n  statement: >-\n    For sequences varying one female parameter at a time, model LC10a encodes size, LC17 a delayed\n    version of size and LC13 the speed of size change; LC4, LC6, LC15, LC16, LC17, LC18, LC21 and\n    LC26 all encode female size.\n  source: Results, Visual feature encoding of the model LC units, paragraphs 4 and 5; Figure 3f,g\n  quote: >-\n    some model LC units perfectly encoded female size (Fig. 3f , top left, LC10a), some model LC\n    units encoded a time-delayed version of size (Fig. 3f , top, middle, LC17), whereas other model\n    LC units encoded the speed at which female size changed ... Model units LC4, LC6, LC15, LC16,\n    LC17, LC18, LC21 and LC26 all encode female size\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (saved_models/KO_models/KO_model0, stimuli/simple_seqs, code/script_get_model_LC_responses_to_simple_stim.py)\n  criterion: >-\n    KO_model0 on the vary-size sequence of the repository (Methods, Analysing model LC responses:\n    size 0.5 to 0.9 and back, periods of 150, 100, 50 and 10 frames). R2 is the squared Pearson\n    correlation over time between the unit response and size, speed (absolute frame-to-frame\n    difference) and velocity (signed difference). A unit encodes a feature at R2 > 0.30 (Figure 5a\n    cut). \"Delayed\" read as the R2 with size peaking at a lag of at least 2 frames (chosen here).\n    Reproduced when LC10a encodes size, LC13 encodes speed with a higher R2 than for size, LC17's\n    size R2 peaks at a positive lag, and at least 7 of the 8 named units encode size or a feature\n    derived from it in Figure 3g's top row (size, speed, velocity); partially reproduced when the\n    8-unit part holds and one of the three examples fails.\n- id: fig3g-distributed-code\n  statement: >-\n    Model LC units encode visual stimuli in a distributed way, each feature by several units and\n    each unit several features.\n  source: Results, Visual feature encoding of the model LC units, paragraph 6; Figure 3g\n  quote: >-\n    We conclude that the model LC units encode visual stimuli in a distributed way: each visual\n    stimulus feature is encoded by multiple model LC units\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (saved_models/KO_models/KO_model0, stimuli/simple_seqs)\n  depends_on:\n  - fig3g-size-encoders\n  criterion: >-\n    The R2 matrix of fig3g-size-encoders extended to all three simple sequences, with features\n    size, position, rotation, their speeds and velocities on their own sequences. At R2 > 0.30:\n    reproduced when every feature row with any entry above 0.30 has at least two units above it,\n    and more than half of the 23 units exceed 0.30 for at least two features; partially reproduced\n    when one of the two holds.\n- id: extfig11-one-hot\n  statement: >-\n    One-hot maximising stimuli selected from courtship drive only the targeted unit for LC9, LC10a,\n    LC11, LC12 and LC15; for the other model LC units, other units respond about as strongly.\n  source: Extended Data Figure 11b legend\n  quote: >-\n    One hot maximization worked for a handful of model LC units (LC9, LC10a, LC11, LC12, LC15 ...\n    one-hot maximization failed to drive a single model LC unit for many of the other LC types\n  data: with_inputs\n  criterion: >-\n    Candidate sequences, 500,000 sequences of 10 frames from control-session training data\n    (Extended Data Figure 11a), reconstructed from the dataset's tracks; drawn at random from\n    control courtship frames (shared details C and S; the paper's draw is not published). Per unit,\n    the sequence maximising exp(r_i) / sum over j not i of exp(r_j) with KO_model0. \"Worked\" when the\n    target's response exceeds every other unit's response on that sequence; the legend's \"similar\n    value\" is not quantified, so readings are (a) strictly largest and (b) larger than every other\n    by at least 20% of the target response (chosen here). Reproduced when, under one reading, the\n    set of units for which it works equals the five named; partially reproduced when it contains at\n    least four of them and at most two others.\n- id: fig4-single-inactivation-small\n  statement: >-\n    Inactivating any single model LC unit causes little drop in predicting control behaviour,\n    whereas cumulative inactivation eventually reduces performance.\n  source: Results, Linking model LC units to behaviour, paragraph 2; Extended Data Figure 12 legend\n  quote: >-\n    Separately inactivating each model LC unit resulted in little to no drop in prediction\n    performance\n  data: with_inputs\n  criterion: >-\n    KO_model0 on held-out control courtship frames (shared detail S); a unit is inactivated by\n    setting it to its mean over the frames (\"knockout-centered\", Methods and code). Performance is\n    R2 for the movement outputs and 1 minus binary cross-entropy for song. Normalized change per\n    Methods (none minus K, divided by none minus all inactivated). Reproduced when for every unit\n    and output the single-unit normalized change is below 0.30 (the Figure 5a cut) and inactivating\n    all units drops each output's performance; partially reproduced when 90% of the 138 unit-output\n    pairs are below 0.30.\n- id: fig4bc-clip-contributors\n  statement: >-\n    Cumulative inactivation shows that LC13 and LC22 contribute most to forward velocity, LC31 to\n    all song types, LC22 to Pfast song, LC13 to turning and sine song and LC10a to sine song, and\n    most model LC units contribute to several behaviours, each behaviour being driven by several\n    units.\n  source: Results, Linking model LC units to behaviour, paragraphs 2 and 3; Figure 4b,c\n  quote: >-\n    The model LC units with the largest changes in performance (for example, LC13 and LC22)\n    contribute the most ... most model LC units contributed to multiple behavioural outputs ... It\n    uncovered a role for LC31 in all types of song production, for LC22 in male forward velocity\n    and Pfast song production ... and for LC13 in turning and the production of sine song. We also\n    found a new role for LC10a in the production of sine song\n  data: with_inputs\n  depends_on:\n  - fig4-single-inactivation-small\n  criterion: >-\n    CLIP as in the Methods on held-out control frames (shared detail S) with KO_model0: greedily\n    inactivate (to the mean) the unit whose removal keeps performance highest, until one unit is\n    left; normalized change per unit as in fig4-single-inactivation-small, increases clipped to 1\n    as the Methods say (the Extended Data Figure 12 legend says positive differences were clipped;\n    both read as no negative contribution). Contribution at normalized change > 0.30 (Figure 5a).\n    \"Turning\" read as angular velocity (and lateral velocity, a variant). Reproduced when LC13 and\n    LC22 are among the last three units of the forward-velocity order, LC31 contributes to all three\n    song outputs, LC22 to forward velocity and Pfast, LC13 to angular velocity and sine, LC10a to\n    sine, and more than half of the units contribute to at least two outputs; partially reproduced\n    when at least four of these six parts hold.\n- id: fig4d-size-forward-sufficient-necessary\n  statement: >-\n    For a female varying only her size, inactivating 10 model LC units leaves the predicted forward\n    velocity unchanged, while inactivating the remaining units causes a large deficit, so those\n    units are sufficient and necessary.\n  source: Results, Linking model LC units to behaviour, paragraph 4; Figure 4d\n  quote: >-\n    inactivating 10 different model LC units ... resulted in no change in forward velocity ... We\n    then inactivated these ‘sufficient’ model LC units (keeping all other model LC units activated)\n    and found a large behavioural deficit\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (saved_models/KO_models/KO_model0, stimuli/simple_seqs)\n  criterion: >-\n    CLIP on the vary-size sequence with KO_model0, the intact output as ground truth (Methods); the\n    10 units inactivated are the first 10 of the CLIP order for forward velocity. Inactivation to\n    each unit's mean over the sequence (code). R2 of the inactivated output against the intact\n    output; normalized change = 1 minus R2. Reproduced when the 10 weakest give a normalized change\n    below 0.30 and inactivating the other 13 gives one above 0.30 (the Figure 5a cut); partially\n    reproduced when one holds.\n- id: fig4e-pslow-all-but-two\n  statement: >-\n    For predicting Pslow song, all model LC units but LC11 and LC25 are required.\n  source: Figure 4e legend\n  quote: >-\n    For predicting Pslow song (right column), all but LC11 and LC25 were required, although not\n    every LC type contributed as strongly\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (saved_models/KO_models/KO_model0, stimuli/simple_seqs, code/script_inactivate_each_model_LC_unit.py)\n  criterion: >-\n    The stimulus is the vary-rotation sequence, as the repository's script pairs it with Pslow.\n    CLIP for Pslow with the intact output as ground truth, 1 minus cross-entropy, inactivation to\n    the mean. Reproduced when LC11 and LC25 are the first two units of the CLIP order and\n    inactivating them together gives a normalized change below 0.30, while adding any third unit\n    raises it above 0.30 (reading a) or above the change for LC11 and LC25 (reading b); partially\n    reproduced when LC11 and LC25 are among the first three.\n- id: fig4f-simple-stimuli-contributors\n  statement: >-\n    For the simple sequences, multiple model LC units contribute to each behaviour and most units\n    to several; LC16, LC17 and LPLC1 contribute to angular velocity when female size varies, and\n    LC12 contributes nothing there though it does for natural courtship.\n  source: Results, Linking model LC units to behaviour, paragraph 5; Figure 4f\n  quote: >-\n    LC16, LC17, and LPLC1 contribute to the angular velocity of the male in our model (Fig. 4f ,\n    ‘vary female size’) ... The results for these simple stimuli differed slightly from those for\n    natural courtship stimuli (for example, white squares for LC12 in Fig. 4f and red squares for\n    LC12 in Fig. 4c )\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (saved_models/KO_models/KO_model0, stimuli/simple_seqs)\n  criterion: >-\n    CLIP on each of the three simple sequences and six outputs, intact output as ground truth,\n    contribution at normalized change > 0.30. Reproduced when LC16, LC17 and LPLC1 contribute to\n    angular velocity on vary size, LC12 contributes to no output on any of the three sequences,\n    every output on every sequence has at least two contributing units, and more than half of the\n    units contribute to at least two sequence-output pairs; partially reproduced when three of the\n    four hold. The LC12 contrast with Figure 4c uses fig4bc-clip-contributors.\n- id: fig5bc-connectome-sharing\n  statement: >-\n    In the FlyWire connectome, 60.2% of presynaptic neuron types project to 2 or more of the LC\n    types and 45.7% to 3 or more; 55.6% of postsynaptic types receive input from 2 or more and\n    32.5% from 3 or more; Li32 projects to 27 of 28 LC types and DNp35 reads out from 7 of 28.\n  source: Results, Distributed connections of the LC population, paragraph 2; Figure 5b,c\n  quote: >-\n    We found that 60.2% of presynaptic neuron types projected to 2 or more LC types and 45.7%\n    projected to 3 or more LC types ... Similarly, 55.6% of downstream neurons of the same type\n    received input from 2 or more LC types and 32.5% received input from 3 or more LC types\n  data: elsewhere\n  where: FlyWire connectome, public release 630, synaptic connection table at codex.flywire.ai\n  expected:\n  - quantity: presynaptic types to 2 or more LC types\n    value: 60.2\n    tolerance: 6.02\n    unit: percent\n  - quantity: presynaptic types to 3 or more LC types\n    value: 45.7\n    tolerance: 4.57\n    unit: percent\n  - quantity: postsynaptic types from 2 or more LC types\n    value: 55.6\n    tolerance: 5.56\n    unit: percent\n  - quantity: postsynaptic types from 3 or more LC types\n    value: 32.5\n    tolerance: 3.25\n    unit: percent\n  - quantity: LC types Li32 projects to\n    value: 27\n    tolerance: 0\n  - quantity: LC types DNp35 receives from\n    value: 7\n    tolerance: 0\n  criterion: >-\n    Synapses summed over all neurons of a type; a connection at 5 or more synapses between an LC\n    type and a partner type (Methods, Connectome analysis). The 28 LC types are the silenced ones\n    split as FlyWire types; the legend names LC10a-f, LC20a-b and LC33a-c, while the Methods list\n    LC31a-c, so readings are (a) LC4, LC6, LC9, LC10a-f, LC11, LC12, LC13, LC15, LC16, LC17, LC18,\n    LC20a-b, LC21, LC22, LC24, LC25, LC26, LC31a-c, LPLC1, LPLC2 and (b) the same with LC33a-c in\n    place of LC31a-c. Denominators are partner types with at least one connection (the paper counts\n    538 presynaptic and 956 postsynaptic types over all 57 LC types; over the 28 is a reading).\n    Whether LC types count as partners of each other is as in Figure 5b,c (they do). Reproduced when\n    all six values are within tolerance under one reading; partially reproduced for four or five.\n- id: extfig2-simulation-recovery\n  statement: >-\n    In simulations with two-layer linear networks, knockout training recovers both the silenced\n    output and the hidden-unit activity of a ground-truth network better than training without\n    knockout, except for hidden units that contribute little to the output, and still does so when\n    only 8 of 16 hidden units are silenced.\n  source: Extended Data Figure 2a-e legend\n  quote: >-\n    the KO network substantially better predicted the activity of the ground truth’s hidden units\n    versus the noKO network’s predictions ... we conclude that knockout training still works to\n    identify a one-to-one mapping (predicting both output/behavior and response) for hidden units\n    that have been silenced\n  data: elsewhere\n  where: GitHub murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\n    (code/extfig2_KO_simulations)\n  criterion: >-\n    Run the repository's simulation scripts (48 inputs, 8 or 16 hidden units, 1 output; 1,000\n    samples per silenced unit and control; independent test set). Reproduced when, in the 8-unit\n    case, KO's R2 of hidden activity exceeds noKO's for at least 6 of 8 units and KO's output R2\n    exceeds noKO's for most silenced units, and in the 16-unit case KO's hidden-activity R2 exceeds\n    noKO's for most of units 1 to 8 and neither recovers units 9 to 16 (R2 below 0.3 for both;\n    chosen here). The simulations draw random weights; the paper's seed is not given, so 10 seeds\n    are run and the outcome taken over seeds (a standard choice).\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && python tools/claims_check.py claims/cowley-2024.yaml paper/10.1038-s41586-024-07451-8.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/cowley-2024.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/cowley-2024.yaml'));c=d['claims']
print(len(c), sum('statistics' in x for x in c), sum('criterion' in x for x in c), sum('expected' in x for x in c))
from collections import Counter;print(Counter(x.get('data','dataset') for x in c))"; git status --short
```

```
36 11 36 12
Counter({'with_inputs': 14, 'elsewhere': 12, 'dataset': 10})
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
?? claims/cowley-2024.yaml
?? scripts
```

**Agent**

I wrote `claims/cowley-2024.yaml` with 36 claims, and the quote checker passes: 36 quotes, 12 statistical values, 0 problems. Nothing is committed.

**Text read.** I read the version of record from Europe PMC (PMC11136655): main text, Methods, the legends of Figures 1 to 5 and Extended Data Figures 1 to 12, and the data and code statements. The only supplement is the Supplementary Tables PDF, which lists the genetic lines. There is no PDF of the article, so I could not see the figure images, and no number in the file is read from a figure. The reference list is also missing from the text.

**Code read.** I read github.com/murthylab/one2one-mapping at commit 211e498. It holds the saved weights for 10 runs each of the three training methods: knockout (the paper's 1-to-1 network), dropout, and no knockout. It also has the network class, the code that rebuilds the male's view from tracking, the three simple stimuli, scripts for inactivating model units, and the simulations of Extended Data Figure 2. It has no training script, no data split, and no code for the behaviour statistics, the imaging analysis, the cumulative inactivation or the connectome analysis.

**Claims.**
- All 36 have a quote, 11 have statistics, 36 have a criterion and 12 have expected values.
- Data: 10 use the dataset alone and 14 use it with the released weights (`with_inputs`).
- 12 use other data (`elsewhere`):
  - 10 use only the released model or the simulation code, on the paper's synthetic stimuli.
  - 1 uses the FlyWire connectome, release 630.
  - 1 uses the blind and wild-type male data of the paper's refs. 9 and 52.

**Details the paper leaves open, and the readings named:**
- **Permutation test statistic:** difference of means, or difference of medians.
- **Held-out frames:** the train/test split is not published, so most frames are training frames for the released weights. Readings: (a) the released weights on 3-s windows drawn as the Methods describe; (b) networks retrained on a new split.
- **Courtship-frame angle:** mean of absolute angles, or absolute value of the mean signed angle.
- **Sine proportion:** sine frames over frames with any song, or over sine plus pulse frames.
- **"In front of the male":** within 45° of his heading, or female position between -0.25 and 0.25.
- **Reliability test (d′):** with an odd number of repeats, drop one or allow unequal halves.
- **Filter fit for the model-versus-neuron comparison:** on z-scored traces or on raw ΔF/F₀.
- **Ridge penalty for the linear mapping:** inner cross-validation or a fixed penalty. Whether the smoothing filter is applied first is also open.
- **Consistency across runs (Extended Data Figures 5 and 6):** inactivation to 0 or to the unit's mean, and whether the test is per unit or averaged over units.
- **The 28 connectome types:** the legend names LC33a-c and the Methods list LC31a-c; both are named as readings.
- **Pslow example in Figure 4e:** the readings differ on whether adding a third unit must push the change past 0.30 or just make it larger.
- **"Network run 1":** taken to be `KO_model0`, because the code's figure scripts load it.
- **Thresholds the paper never quantifies:** "encodes", "responds", "similar value" and "almost no" are judged with the paper's own R² cut of 0.30 from Figure 5a. Where that does not apply, I set a threshold and the criterion says it is mine.

**Where the code and the Methods disagree:**
- The code's default learning rate is 1e-2; the Methods say 1e-3.
- The code scales female size so that 1 is 90°; the Methods say 180°. I followed the Methods, with the code's scale as a variant.

**Missing from the paper:**
- The numbers that appear only in figures: the R² of Figure 1f and the correlations of Figure 1g,h and Extended Data Figure 4. Those claims have no expected value.
- The reference list, so ref. 59 (the noise-corrected R² estimator) and refs. 9 and 52 (the blind-male data) are known only by number. The blind-male data have no archive or identifier in the text.
- The initial weights of the untrained comparison network, which the repository does not hold.

## End of run

40 turns, 6 minutes, $2.78 at API prices, result: success.
