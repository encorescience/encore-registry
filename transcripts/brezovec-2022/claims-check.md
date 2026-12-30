# brezovec-2022 · claims-check · run 52410550504

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs tools; wc paper/*.txt claims/brezovec-2022.yaml; python tools/claims_check.py claims/brezovec-2022.yaml paper/*.txt; grep -n -i -A60 "reader" docs/protocol.md | head -200
```

**Agent calls Read**

```json
{
 "file_path": "claims/brezovec-2022.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Brezovec, Berger, Hao, Chen, Druckmann & Clandinin, "Mapping the neural dynamics of
2	# locomotion across the Drosophila brain" (Current Biology, doi:10.1016/j.cub.2023.12.063), on
3	# dandiset 000727.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-28, protocol as stated in docs/protocol.md.
7	#
8	# Text read: the author manuscript in PubMed Central (PMC13747254), full text with STAR Methods,
9	# and its supplement (NIHMS1956144-supplement-2.pdf: Figures S1 to S7 and Table S1). The version of
10	# record was not read. The images of the main Figures 1 to 7 were not supplied, only their legends;
11	# no number below was read from a main figure. Figures S2 to S7 were viewed as images.
12	#
13	# Code read: https://github.com/lukebrez/brezovec_topography, commit bc5b65c (2023-08-16). It holds
14	# scripts for preprocessing, supervoxels, correlation, linear models, cross-correlation filters,
15	# deconvolution, and the connectome analyses. It holds no script for the peak time or width of a
16	# filter, the category map of Figure 1D, the functional regions of Figure 5B to 5E, or the NBLAST
17	# comparison of Figure S7E to S7H. It holds no data.
18	#
19	# Seen of the dataset: its title and description on the archive only. No data and no file list.
20	#
[... 1144 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p paper/*.txt; tail -40 claims/yang-2019.yaml; sed -n 144,186p docs/protocol.md; which pdftotext pdftoppm
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 330,717p paper/*.txt | cut -c1-6000 | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent**

The first output was truncated; I'll read the main text in pieces.

**Agent calls Bash**

```bash
sed -n 1,330p paper/*.txt > $TMPDIR/m.txt; wc -c $TMPDIR/m.txt; head -c 29000 $TMPDIR/m.txt | tail -c 23000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +33500 $TMPDIR/m.txt | head -c 26000
```

```
s list by sweeping across a connectivity threshold (See Methods ). Within the resulting 2D space, we computed isocontours for two variables: the number of neurons in the network, and the network Sørensen-Dice score ( Figure 6C and Figure S7 ). We observed smooth gradients and only one local minimum for each variable, demonstrating that our approach converged on a single grid region. In parallel, instead of using the Sørensen-Dice coefficient to construct a binary of synapses, we constructed a weighted mask that incorporated the fraction of each neuron’s synapses. We then intersected the network identified by the binarized Sørensen-Dice coefficient with the network identified by the weighted synapse fraction, and selected neurons common to both. This procedure converged on a small subnetwork of neurons that were highly interconnected, covered a high fraction of the behavior map, and whose constituent neurons overlapped highly with the behavioral mask.

Using this approach, we identified the networks associated with changes in angular and forward velocity ( Table S1 ). We then imbedded the 48 cells in the ipsilateral turning network and the 54 cells in the forward velocity network within the same force-directed spring graph to visualize the structure of these networks and their connections ( Figure 6D and Figure S6E ). We found the turning subnetwork comprised two distinct subnetworks that was bridged by a single forward velocity subnetwork. One of these turning subnetworks spanned motor regions, including the LAL, the IPS, and the SPS, and contained five DNs, while the other turning subnetwork covered a sensory processing and association region, the LH, and contained no DNs. Strikingly, although the turning and forward networks extend over substantially different regions of the brain ( Figure 1 and Figure 5 ), the two networks are nonetheless highly interconnected, identifying candidate cells that enable these two behavioral signals to interact to guide walking.

## 
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59500 $TMPDIR/m.txt | head -c 28000
```

```
= (1-e-t/4)*(-e-t/8) 101 . We expanded this function into a Toeplitz matrix, which allowed us to solve for the deconvolution using least-squares 102 .

## Registration of Connectome to Functional Data

The connectome was registered to our functional neural recordings as done previously 80 . Briefly, the coordinates of the synapses of all neurons in the hemibrain connectome were fetched using neuprint, and transformed into the space of JRC2018F using the flybrains Python package 103 . This was followed by registering JRC2018F into our Functional Drosophila Atlas using BIFROST, and applying the transforms to the synapses 80 .

## Parcellation of Functional Data for Comparison to Connectome

We wished to parcellate the functional data on a spatial scale that did not exceed the spatial accuracy of the connectome to functional data registration. Previous work estimated this accuracy to be approximately 5um. Additionally, we wished to agglomerate across z-slices to form 3-dimensional clusters. As before, we used agglomerative clustering with Ward linkage and a connectivity constraint on the full neural recording time series. Because we were fitting the entire volume of neural data at once (i.e. across z-slices), we used neural data from only one representative individual fly to facilitate the computation. Before clustering, we masked all voxels that did not contain any synapses in the hemibrain connectome. We selected a median cluster size of 1,000um3, or approximately 10μm in diameter, which was achieved with 5,000 clusters.

## Connectivity of Functional Regions

For each of the 5,000 clusters, we calculated the correlation of the cluster-averaged neural activity from the entire dataset (9 flies) to behavior (forward velocity and ipsilateral turning velocity). We then binarized these clusters as either containing information about behavior, or not (separately for forward and turning), by setting three Pearson’s R correlation thresholds of 0.1, 0.15, and 0.2. This gave u
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 144,186p docs/protocol.md; tail -30 claims/yang-2019.yaml; which pdftotext pdftoppm; python -c "import fitz; print(fitz.__doc__)"; curl -sI -m 20 https://github.com/lukebrez/brezovec_topography | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
tail -c +28900 $TMPDIR/m.txt | head -c 4800; mkdir -p $TMPDIR/code; cd $TMPDIR/code && git clone -q https://github.com/lukebrez/brezovec_topography r && cd r && git log --format='%H %ad' | head -3 && git ls-files | xargs wc -l | tail -80
```

```
n atlas, the Functional Drosophila Atlas (FDA), in which the anatomy of the in vivo brain was registered to the anatomy of the ex vivo , fixed brain that contains the “hemi-brain” connectome 80 . By aligning our functional imaging dataset to the FDA, we could assign individual voxel to locations of specific neurites and synapses in the connectome with a spatial resolution of approximately 5μm 80 . However, as each voxel spans 2.6μm × 2.6μm × 5μm, it typically contains neurites from approximately 10 neurons, making the assignment of unique neural sources to an individual voxel signal ambiguous. However, because each neuron spans a large volume, its contribution to the functional signal will be distributed across many voxels. As functional signals sharing a common relationship to behavior span thousands of voxels, we hypothesized that we could identify candidate source neurons whose spatial distribution of synapses aligns with the positions of voxels with similar behavioral signals.

As an initial assessment of whether our functional recordings have any relationship to the connectome, we asked if voxels that contain information about behavior are more strongly connected to each other in the connectome than expected by chance. To define a null distribution that captures the relationship between distance and connectivity, we set a range of Euclidian distance bins, and for each, generated a bootstrapped distribution of connectivity (defined by the number of synapses per unit volume) of voxels within the bin across the entire hemibrain ( Figure S6 ). This analysis revealed that voxels that were 5μm apart displayed an average normalized connection strength of 0.71, while voxels that are 100um apart have an average normalized connection strength of 0.01 (see Methods ). In contrast, if the voxels were first filtered to include only voxels that have a Pearson’s correlation above 0.2 to angular velocity, they displayed a much higher connection strength of 6.33 and 0.18, respec
[... 26 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2023.12.063.supp.pdf",
 "pages": "1-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat README.md correlation_analysis.py supervoxel_creation.py deconvolution.py preprocessing_neural_data.py
```

```
# brezovec_topography

[![DOI](https://zenodo.org/badge/679333196.svg)](https://zenodo.org/badge/latestdoi/679333196)

Custom code associated with:

Mapping the neural dynamics of locomotion across the Drosophila brain

Luke E. Brezovec, Andrew B. Berger, Yukun A. Hao, Feng Chen, Shaul Druckmann, Tom R. Clandinin*

*author for correspondence trc@ stanford.edu

Fairchild D200 299 W. Campus Drive Department of Neurobiology Stanford University Stanford, CA 94305

Please note that this code base was designed to run on our custom compute clusters and as such is not runnable out of the box on arbirary systems. However, any additional information required to reanalyze the data reported in this paper is available from the lead contact upon request. Please email [removed: an e-mail address] or [removed: an e-mail address] with questions.
#######################
### Import Packages ###
#######################

import os
[... 344 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat cross_correlation_analysis.py instantaneous_glm_unique.py
```

```
#######################
### Import Packages ###
#######################

import os
import sys
import numpy as np
import argparse
import subprocess
import json
import time
from scipy.interpolate import interp1d
import scipy
import nibabel as nib
import bigbadbrain as bbb
import dataflow as flow

#####################
### Main Function ###
#####################
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat connectome_connectivity_across_distance_bins.py connectome_enriched_for_DNs.py connectome_identify_neural_network.py
```

```
#######################
### Import Packages ###
#######################

import numpy as np
import os
import nibabel as nib
import ants
import brainsss
import matplotlib.pyplot as plt
import psutil
from sklearn.cluster import AgglomerativeClustering
from sklearn.feature_extraction.image import grid_to_graph
import time
import scipy
import itertools
import random
import h5py
from mpl_toolkits.axes_grid1 import ImageGrid

[... 559 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat adjacency_matrix.py load_behavior_fictrac.py find_temporal_break_point.py; which mutool gs convert; python -c "import pypdf" ; python -c "import pdfplumber"; python -c "import PIL; print('pil')"; ls -la paper
```

```
#######################
### IMPORT PACKAGES ###
#######################

from collections import defaultdict
from collections import Counter
import numpy as np
from tqdm import tqdm_notebook,tqdm
import copy
import os
import pickle
from multiprocessing import Pool
import multiprocessing
from functools import partial
from multiprocessing import Semaphore
import time
import tables
import h5py

########################
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; sed -n 90,257p linear_filters.py; cd  cat > $TMPDIR/x.py <<'E'
import re,zlib,sys
d=open(sys.argv[1],'rb').read()
for m in re.finditer(rb'(\d+) 0 obj(.{0,800}?)stream\r?\n',d,re.S):
    h=m.group(2)
    if b'/Image' in h: print(m.group(1),re.sub(rb'\s+',b' ',h)[:400], m.end())
E
python -I $TMPDIR/x.py paper/*.pdf
python -I - <<'E'
import re
t=open('paper/10.1016-j.cub.2023.12.063.txt').read()
s=t[t.rindex('Turning Network'):t.rindex('Table S1. Names')]
L=[x.strip() for x in s.split('\n')]
L=L[L.index('Cell Name',4)+1:]
# rows of 4
i=0;T=[];F=[]
v=[x for x in L]
print(v[-40:])
ids=[]
j=0
seq=[]
while j<len(v):
    if re.fullmatch(r'\d{9,}',v[j]): seq.append((v[j],v[j+1])); j+=2
    else: 
        seq.append(('',v[j])) if v[j] else None; j+=1
seq=[a for a in seq if a[0]]
print(len(seq))
T=seq[:108:2]+seq[108:]; F=seq[1:108:2]
print(len(T),len(F)); print(set(a for a,b in T)&set(a for a,b in F))
print(len({b for a,b in T}),len({b for a,b in F}))
print(T);print(F)
E
```

Result: not kept, because it reads the paper's text.

**Agent**

Decoding the supplement's embedded images to check the values said to be printed in panels.

**Agent calls Bash**

```bash
cat > $TMPDIR/y.py <<'E'
import re,zlib,sys,struct
d=open(sys.argv[1],'rb').read(); out=sys.argv[2]
for m in re.finditer(rb'/Subtype /Image\s+/Width (\d+) /Height (\d+)(.{0,250}?)stream\r?\n',d,re.S):
    w,h=int(m[1]),int(m[2]); print(w,h,m[3][-150:])
    try: raw=zlib.decompressobj().decompress(d[m.end():])
    except Exception as e: print(e); continue
    n=len(raw)//(w*h); print(n)
    if n<1: continue
    if n>3: n=3
    def png(name,x0,y0,x1,y1,s=1):
        rows=b''.join(b'\0'+raw[(y*w+x0)*n:(y*w+x1)*n] for y in range(y0,y1))
        c=lambda t,b: struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
        open(name,'wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',x1-x0,y1-y0,8,2 if n==3 else 0,0,0,0))+c(b'IDAT',zlib.compress(rows))+c(b'IEND',b''))
    k=m.start()
    png(f'{out}/im{k}.png',0,0,w,h)
E
mkdir -p $TMPDIR/img; python -I $TMPDIR/y.py paper/*.pdf $TMPDIR/img; ls -v $TMPDIR/img
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/im3594724.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/im2536227.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/im6511499.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/im7411578.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/im5402471.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/im4650330.png"
}
```

Result: no output.

## Prompt

[Image: original 2551x3301, displayed at 1546x2000. Multiply coordinates by 1.65 to map to original image.]

**Agent**

The images confirm the printed values (0.038, 0.028, R = 0.49) and turn up a few further points. Applying the corrections now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/brezovec-2022.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""# comparison of Figure S7E to S7H. It holds no data.
""","""# comparison of Figure S7E to S7H. find_temporal_break_point.py ("associated with figure 3") finds the
# onset of the difference between the hemispheres' turning filters, a measure the paper never
# reports. It holds no data.
""")
r("""# Seen of the dataset: its title and description on the archive only. No data and no file list.
""","""# Seen of the dataset: its title and description on the archive only. No data and no file list.
# Version cited: the key resources table links the draft (dandiarchive.org/dandiset/000727/draft), so
# the paper names no published version.
""")
r("""#     in the text).
""","""#     in the text). The bars of Figure S7E and of S7G each add up to about 59 cells.
#   - The Introduction calls the neurons of the two networks "completely distinct"; Table S1 lists
#     LHCENT3_R (487144598) in both.
#   - The Methods print the GCaMP6f impulse response with a minus sign, (1-e-t/4)*(-e-t/8); the code
#     flips its sign, so that it is positive.
""")
r("""    slice's time stamps (code, correlation_analysis.py). The velocities""","""    slice's time stamps (code, correlation_analysis.py). Left and right rotational velocity are the
    two signs of the rotational velocity, each clipped at zero and taken as positive (Figure 1B
    legend; 'Z_pos' and 'Z_neg' in the code). The velocities""")
r("""    value: 4
    tolerance: 0.4
    unit: "%"
""","""    value: 4
    tolerance: 0.5
    unit: "%"
""")
r("""    correlated (Figure 1D legend), on the maps""","""    correlated (Figure 1D legend). The tolerance on the 4% is 0.5, the rounding of the printed number,
    which is wider than 10%. The sets are taken on the maps""")
r("""    (1-exp(-t/4))*exp(-t/8). The Methods give
    no unit""","""    (1-exp(-t/4))*exp(-t/8), positive as in the code (the Methods print a minus sign before the second
    factor). The Methods give no unit""")
r("""  quote: >-
    including the Inferior Posterior Slope (IPS) the Gorget""","""  quote: >-
    neural activity in olfactory regions as well as the mushroom body continued to correlate with
    future changes in angular velocity ... including the Inferior Posterior Slope (IPS) the Gorget""")
r("""    out); (b) on the fitted data, as the code does. The walking""","""    out); (b) on the fitted data, as the code does. A negative coefficient of determination, possible
    on held-out data, has no square root and the paper does not say how it was handled; it is set to
    zero, as an assumption, and the number of such supervoxels is reported. The walking""")
r("""paragraph 3; Figure 5B and 5C
  quote: >-
    we found that all three""","""paragraph 3; Figure 5B and 5C; Figure S5B (by anatomical region)
  quote: >-
    we found that all three""")
r("""own above the threshold. Partially""","""own above the threshold (this comparison is this reader's). Partially""")
r("""paragraph 3; Figure 5C
""","""paragraph 3; Figure 5C (the text cites 5D and 5E)
""")
r("""    value: 0.01
    tolerance: 0.001
""","""    value: 0.01
    tolerance: 0.005
""")
r("""    the sum of the two volumes. Pairs""","""    the sum of the two volumes. The product has a direction; the code averages the two directions of
    each pair, which the Methods do not say, and the code is followed. Pairs""")
r("""by 2.6 um, where z is 5 um; true distances are used and the
    code's are a variant.""","""by 2.6 um, where z is 5 um; true distances are used and the
    code's are a variant. The tolerance on 0.01 is 0.005, the rounding of the printed number, which is
    wider than 10%.""")
r("""    code (connectome_identify_neural_network.py). The contours""","""    code (connectome_identify_neural_network.py); Figure S7A also shows synapse fractions of 0.05 and
    0.15, which the code's grid lacks, so the grid with them added is a variant. The Dice score of a
    network is that of its cells' summed synapses against the mask, both cut at the midline, taken at
    whichever of 17 synapse thresholds from 1 to 500 gives the highest score (code; the Methods do not
    say so). The contours""")
r("""is 48 in the text and 59 in Table S1; a match""","""is 48 in the text and 59 in Table S1 (and about 59 in the histograms of Figure S7E and S7G); a match""")
r("""    of Table S1, or the networks of fig6d-network-sizes; both are readings. Edges""","""    of Table S1, or the networks of fig6d-network-sizes; both are readings. LHCENT3_R is in both lists
    of Table S1 and is taken as a forward cell, the color it has in Figure S6E. Edges""")
r("""    reproduce the claim. Partially""","""    reproduce the claim. Whether OA-VPM3 is in the recovered network is also required. Partially""")
r("reproduce the claim. Whether OA-VPM3 is in the recovered network is also required.","reproduce the claim. OA-VPM3 must be in the recovered network too.")
r("""- id: fig6e-forward-network-composition
""","""- id: fig6d-networks-distinct
  statement: The neurons of the angular velocity network and those of the forward velocity network are completely distinct.
  source: Introduction, last paragraph; Table S1
  quote: >-
    even though the neurons associated with angular and forward velocities are completely distinct,
    they are nonetheless tightly interconnected
  data: with_inputs
  criterion: >-
    The number of hemibrain cells found in both networks of fig6d-network-sizes. A claim of absence
    settled by a count. Reproduced when no cell is in both, under the reading adopted there; not
    reproduced otherwise. The count under each reading is shown, beside that of Table S1, which lists
    one cell, LHCENT3_R (487144598), in both networks. The table alone tests the paper's bookkeeping
    and does not decide the outcome.
  depends_on:
  - fig6d-network-sizes
- id: fig6e-forward-network-composition
""")
r("""- id: figs7-candidates-not-replaceable
""","""- id: fig3cd-turning-input-regions-lead
  statement: >-
    Activity in the neuropils that hold the inputs to the descending neurons of the turning network,
    the Lateral Accessory Lobe (LAL), the Inferior Posterior Slope (IPS), the Wedge (WED) and the
    Anterior Optic Tubercle (AOTU), precedes changes in turning.
  source: Discussion, Bridging brain-wide activity to networks and neurons, paragraph 2; Figure 3C and 3D
  quote: >-
    including the Lateral Accessory Lobe (LAL), the Inferior Posterior Slope (IPS), the Wedge (WED),
    and the Anterior Optic Tubercle (AOTU). Consistent with a role for these input neurons in
    controlling rotational velocity, functional signals in these neuropiles preceded changes in
    turning behavior
  data: with_inputs
  criterion: >-
    Peak times of the turning filters, for the ipsilateral turn, with the three readings of
    fig3cd-angular-motor-regions-lead for when a region leads. Reproduced when, under one reading, all
    four regions lead in both hemispheres; partially reproduced when at least two do. The Wedge is not
    among the regions of Figure S2 or S5; if the atlas used does not hold it, the other three decide
    and its absence is a deviation.
  depends_on:
  - fig3-peak-time-range
- id: figs7-candidates-not-replaceable
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-28
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added the dataset version the paper cites (the draft, key resources table), which the author needs to choose a version. Added find_temporal_break_point.py to the account of the code, which had left out a script labelled for Figure 3.
  - Header. Added three inconsistencies in the paper. LHCENT3_R is in both lists of Table S1 although the Introduction calls the networks completely distinct, the bars of Figure S7E and S7G add up to about 59 turning cells and not 48, and the Methods and code differ in the sign of the impulse response.
  - fig1c-39-percent-correlated. The criterion did not say how left and right rotational velocity are formed. Added that each is one sign of the rotational velocity, clipped at zero (Figure 1B legend; code).
  - fig1d-tuning-category-volumes. The tolerance on 4% was 0.4, narrower than the rounding of the printed number; now 0.5, with the reason.
  - fig3-peak-time-range. Added that the Methods print the impulse response with a minus sign and that the code makes it positive.
  - fig3cd-angular-motor-regions-lead. The quote covered only the motor areas; extended to the olfactory regions and the mushroom body, which the statement also names.
  - fig5a-unique-maps-sparser. Accuracy is a square root, undefined when held-out variance explained is negative. The paper does not treat this case; the criterion now names it as open and sets it to zero as an assumption.
  - fig5c-correlated-when-stopped. Source now includes Figure S5B, since the text cites Figure S5 for this finding. The comparison with correlations above the threshold is now marked as the reader's.
  - fig5c-one-component-when-moving. Source now says that the text cites Figure 5D and 5E, though by its legend 5C holds the correlations.
  - figs6a-turning-voxels-connected. The tolerance on 0.01 was 0.001, narrower than the rounding of the printed number; now 0.005, with the reason. Added that the code averages the two directions of each pair, which the Methods leave out.
  - fig6d-network-sizes. Added how the code scores a network (cut at the midline, best of 17 synapse thresholds), which the Methods do not give and which sets where the Dice contour falls. Added the synapse fractions of Figure S7A that the code's grid lacks, as a variant.
  - fig6d-two-turning-subnetworks. Added how the cell listed in both networks is treated (forward, as colored in Figure S6E).
  - fig6e-forward-network-composition. The statement names OA-VPM3 but the criterion did not test it; it does now.
  - fig6d-networks-distinct. New claim. The Introduction states this as a main result and no claim covered it.
  - fig3cd-turning-input-regions-lead. New claim. The Discussion states this result, and no claim covered the timing of LAL, WED or AOTU.
  - Checked without change. The values printed in Figure S3B and S3C, the counts of Table S1 (59 and 54 cells; 13, 4, 5, 5 and 3 types; 15, 7, 7, 7 and 4 cells) and the code's settings at commit bc5b65c agree with the file.
  - Open. The images of the main figures were not available, so the Venn numbers of Figure 1D, the panels of Figures 2 to 4 and the stars of Figure 5C could not be checked.
  - Open. The text's 48 turning cells and the 59 of Table S1 cannot be reconciled from the paper; both stay as readings.
  - Open. The notch filter's width, the contours chosen for three of the four network searches, the fly used for the 5000 clusters and the test of Figure 5C are given nowhere; the criteria name readings or assumptions.
  - Open. Many findings on maps and gradients are shown only as images, with no measure in the paper; their measures and cutoffs are the reader's, and are marked so, and outcomes that rest on them rest on an assumption.
  - Open. The remark that the inputs of the three descending neurons are highly interconnected (Results, last section) has no number or panel of its own and was not given a claim.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py; python tools/claims_check.py claims/brezovec-2022.yaml paper/*.txt; grep -nwi "rather" claims/brezovec-2022.yaml; grep -n "—" claims/brezovec-2022.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/brezovec-2022.yaml'));print(len(d['claims']),[type(x).__name__ for x in d['checks'][0]['changes'] if not isinstance(x,str)],d['checks'][0]['date'])"; git status --short; git diff --stat; rm -rf $TMPDIR/code $TMPDIR/img
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/e.py'; s=open(p).read()
s=s.replace('r("""    (1-exp(-t/4))*exp(-t/8). The Methods give\n    no unit"""','r("""(1-exp(-t/4))*exp(-t/8). The Methods give\n    no unit"""')
s=s.replace('"""    (1-exp(-t/4))*exp(-t/8), positive','"""(1-exp(-t/4))*exp(-t/8), positive')
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/brezovec-2022.yaml paper/*.txt; grep -nwi "rather" claims/brezovec-2022.yaml; grep -n "—" claims/brezovec-2022.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/brezovec-2022.yaml'));print(len(d['claims']),[x for x in d['checks'][0]['changes'] if not isinstance(x,str)],d['checks'][0]['date'])"; git diff --stat; awk 'length>105' claims/brezovec-2022.yaml | head -4 | cut -c1-120
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/brezovec-2022.yaml: 54 claims, 54 quotes, 1 statistical values, 0 problems`. It was 52 claims with 0 problems before my edits.

I checked the file against the text, the supplement figures and the paper's code at commit bc5b65c. I did not look at the dataset's data.

## Changes, by claim
- **Header:**
  - Added that the paper cites the draft version of the dandiset.
  - Added a Figure 3 script that the account of the code had left out.
  - Added three inconsistencies in the paper: LHCENT3_R is in both network lists, the Figure S7E and S7G bars add up to about 59 turning cells and not 48, and the impulse response has opposite signs in the Methods and the code.
- **fig1c-39-percent-correlated:** says how left and right turning velocity are formed.
- **fig1d-tuning-category-volumes, figs6a-turning-voxels-connected:** two tolerances were narrower than the rounding of the printed numbers (4% and 0.01), so I widened them to 0.5 and 0.005. figs6a also notes that the code averages the two directions of each pair.
- **fig3-peak-time-range:** notes the sign of the impulse response.
- **fig3cd-angular-motor-regions-lead:** the quote now covers the olfactory regions and mushroom body.
- **fig5a-unique-maps-sparser:** negative held-out variance explained is named as an open detail, set to zero as an assumption.
- **fig5c-correlated-when-stopped, fig5c-one-component-when-moving:** sources corrected. In the first, one comparison is now marked as the reader's own.
- **fig6d-network-sizes:** added how the code scores a network, and a variant grid from Figure S7A.
- **fig6d-two-turning-subnetworks:** says how the cell in both lists is treated.
- **fig6e-forward-network-composition:** now tests for OA-VPM3, which the statement names.
- **New claims:** `fig6d-networks-distinct` (Introduction) and `fig3cd-turning-input-regions-lead` (Discussion).

## Still open
- The main figure images were not available, so the Figure 1D numbers, the panels of Figures 2 to 4 and the Figure 5C stars are unchecked.
- The paper gives 48 turning cells in the text and 59 in Table S1. Both stay as readings.
- The paper does not give the notch filter width, three of the four network contours, the fly used for clustering or the Figure 5C test.
- Many map and gradient claims rest on measures and cutoffs the reader chose, because the paper gives none. They are marked as such.
- The remark that the inputs to the three descending neurons are highly interconnected has no number or panel, so it has no claim.

**Ready:** yes (`ready: true`). Nothing was committed or pushed.

## End of run

26 turns, 3 minutes, $1.91 at API prices, result: success.
