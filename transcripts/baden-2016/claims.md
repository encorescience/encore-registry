# baden-2016 · claims · run 51880664228

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims; wc paper/*.txt; head -c 1500 paper/*.txt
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; head -c 1500 paper/*.txt; ls claims | grep baden; cat papers/datasets/baden-2016.yaml; cat tools/claims_check.py | head -80; ls claims | grep -v -- '-20'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1,150p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '151,306p' paper/*.txt
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -ln "archive: dryad" claims/*.yaml | head; git log --oneline | head -3; ls questions papers/author-notes 2>/dev/null | grep -i baden
```

Result: not kept, because it reads the paper's text.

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
[... 340 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature16468.txt",
 "limit": 115,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature16468.txt",
 "offset": 116,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il "supplement.*\(not under\|not supplied\|was not\|not in the\|missing\|not available\|not read\)" claims/*.yaml | head -20; grep -ih "^#.*supplement" claims/*.yaml | head -50; grep -rn -i "supplement" docs/paper-first.md docs/pipeline.md docs/agents/*.md | head -30
```

```
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/allen-2026.yaml
claims/alonso-2020.yaml
claims/arbabi-2023.yaml
claims/arsenault-2019.yaml
claims/asari-2009.yaml
claims/azimi-2020.yaml
claims/bezaire-2016.yaml
claims/blasing-2022.yaml
claims/bonnevie-2013.yaml
claims/boran-2019.yaml
claims/bressan-2026.yaml
claims/burman-2023.yaml
claims/chen-2013.yaml
claims/chen-2017.yaml
claims/chu-2014.yaml
claims/costabile-2023.yaml
claims/crandall-2007.yaml
claims/dembrow-2024.yaml
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; for u in http://www.retinal-functomics.org https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.d9v38; do echo "== $u"; curl -sSL -m 60 -w '\n%{http_code} %{url_effective}\n' "$u" | head -c 7000; done
```

**Agent calls WebSearch**

```json
{
 "query": "Baden Berens Euler 2016 retinal ganglion cells functional diversity Matlab code visualization retinal-functomics github berenslab clustering BadenEtAl RGCs"
}
```

```
== http://www.retinal-functomics.org
<!DOCTYPE html>
<!--[if IE 7]>
<html class="ie ie7" lang="en-GB">
<![endif]-->
<!--[if IE 8]>
<html class="ie ie8" lang="en-GB">
<![endif]-->
<!--[if !(IE 7) & !(IE 8)]><!-->
<html lang="en-GB">
<!--<![endif]-->
<head>
	<meta charset="UTF-8" />
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<link rel="profile" href="http://gmpg.org/xfn/11" />
	<title>retinal-functomics &#8211; datasets and code</title>
<meta name='robots' content='noindex, nofollow' />
<link rel='dns-prefetch' href='//fonts.googleapis.com' />
<link rel="alternate" type="application/rss+xml" title="retinal-functomics &raquo; Feed" href="http://retinal-functomics.net/feed/" />
<link rel="alternate" type="application/rss+xml" title="retinal-functomics &raquo; Comments Feed" href="http://retinal-functomics.net/comments/feed/" />
[... 33 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR"; for u in http://www.retinal-functomics.org https://eulerlab.de/data/; do echo "== $u"; curl -sSL -m 60 "$u" -o p.html; python3 -I - p.html <<'E'
import re,sys,html
t=open(sys.argv[1],errors='replace').read()
t=re.sub(r'(?s)<(script|style).*?</\1>','',t)
i=t.find('<body')
for a,b in re.findall(r'href=["\']([^"\']+)["\'][^>]*>(.*?)</a>',t[i:],re.S): 
    print(a,'|',re.sub('<[^>]+>','',b).strip()[:80])
print(re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t[i:])))[:5000])
E
done
echo == PMC; curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4724341/supplementaryFiles" -o supp.zip -w '%{http_code} %{size_download}\n'; file supp.zip; unzip -l supp.zip | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR"; mkdir -p code supp; curl -sSL -m 120 http://eulerlab.de/wp-content/uploads/2015/12/Baden_et_al_2016_visualization.zip -o code.zip -w '%{http_code} %{size_download}\n'; sha256sum code.zip; unzip -l code.zip; unzip -qo code.zip -d code -x '*.mat'; find code -type f | head -50; wc -l $(find code -name '*.m' | tr '\n' ' ') 
for u in https://pmc.ncbi.nlm.nih.gov/articles/instance/4724341/bin/NIHMS739303-supplement-4.pdf "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC4724341"; do curl -sSL -m 60 "$u" -o supp/x -w '%{http_code} %{size_download} %{content_type}\n'; file supp/x; head -c 600 supp/x | strings | head -12; done
curl -sSL -m 60 https://www.nature.com/articles/nature16468 | grep -o 'href="[^"]*MOESM[^"]*"' | sort -u
```

**Agent calls Bash**

```bash
curl -sS -m 60 https://api.github.com/repos/philippberens/ret2p-matlab | grep -E 'full_name|description|pushed_at|default_branch|message'; curl -sS -m 60 "https://api.github.com/repos/philippberens/ret2p-matlab/git/trees/HEAD?recursive=1" | grep -E '"path"|"sha"' | head -300; curl -sS "https://api.github.com/repos/philippberens/ret2p-matlab/commits?per_page=3" | grep -E '"sha"|"date"' | head
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat "$TMPDIR/code/plotStamp.m" "$TMPDIR/code/plotOverview.m"
```

```
function f = plotStamp(data,clus,groups)
% f = plotStamp(data)
%   Plot the cluster/group stamps as shown in Fig. S2. 
%   
%   Left figure:
%   Upper panels show all cells allocated to a certain group or
%   cluster. Lower panels shows means and 1SD error bars.
%
%   Right figure:
%   Grey lines show density estimate from entire population, blue lines for
%   group/cluster selected. Density estimates were produced with optimal
%   kernel width as estimated by ksdensity. Dashed lines indicate medians.
%   For DSi/OSi, the percentage indicates the fraction of significantly
%   tuned cells.
%
%   Input:
%       data    data structure
%       clus    group or cluster idx
%       groups  if 1, groups are shown (default)
%               if 0, clusters are shown    
[... 484 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; curl -sSL -m 60 -A 'Mozilla/5.0' https://www.nature.com/articles/nature16468 -o n.html -w '%{http_code} %{size_download} %{url_effective}\n'; grep -oE '[^"]*(MOESM|supplementary|suppinfo)[^"]*' n.html | sort -u | head -20; mkdir -p r2p; for f in Trace TraceRf ; do curl -sS -m 60 "https://raw.githubusercontent.com/philippberens/ret2p-matlab/479d5d9d28704174f59da872d35148c5303fc3e2/%2Bret2p/$f.m" -o r2p/$f.m; done; wc -l r2p/*; cat r2p/Trace.m r2p/TraceRf.m; curl -sS "https://raw.githubusercontent.com/philippberens/ret2p-matlab/479d5d9d28704174f59da872d35148c5303fc3e2/README.md"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/baden-2016.yaml <<'EOF'
# Claims for Baden, Berens, Franke, Roman Roson, Bethge & Euler (2016), "The functional diversity
# of retinal ganglion cells in the mouse", Nature 529, 345-350, doi:10.1038/nature16468.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The reader has not seen the dataset's data or files, only
# its title and description on Dryad (doi:10.5061/dryad.d9v38, version 1).
#
# Text read: paper/10.1038-nature16468.txt, labelled version of record, flattened from the JATS XML
# of PubMed Central PMC4724341. It holds the main text, the Methods, and the legends of Figures 1 to
# 5 and Extended Data Figures E1 to E10. No PDF was supplied, so no figure was seen, and values shown
# only in a figure are said to be so.
#
# Not supplied and not read: the Supplementary Information (SI Data 1 and 2, the one-page summaries
# of each cluster and group; SI Tables 1 and 2, published coverage factors and type counts; SI
# Discussion; SI Videos 1 and 2). An attempt to fetch it from Europe PMC gave an empty file. No claim
# takes a number from it. Every number below is printed in the main text, Methods or legends. The SI
# may hold details that are named as open here.
#
# Code read: the paper links http://www.retinal-functomics.org for "Matlab code for visualization".
# The authors' data page (https://eulerlab.de/data/) gives it as Baden_et_al_2016_visualization.zip
# (no repository or commit; sha256 7da6ef12000d890cc414840e43b050a2c9f4c74cb5f7b2ea4513a32a3650ffac):
# plotOverview.m, plotStamp.m and shadedErrorBar.m, dated 2015-12-29. It only plots. There is no code
# for the features, clustering, grouping, receptive fields, coverage factor or statistics. It settles
# these points, cited below as "plotStamp.m" or "plotOverview.m":
# - Group index 1 to 32 are RGC groups, above 32 are amacrine cells (AC).
# - A cell is direction tuned when its p-value (cell_dp) is below 0.05, orientation tuned when its
#   p-value (cell_op) is below 0.05; the share is taken over all cells of the group.
# - Staining is positive when SMI-32 > 0, melanopsin > 0, PV > 0, GAD67 > 0.5, and negative at 0
#   (GAD67 < 0.5); cells without a value are left out of the denominator.
# - Chirp events are at 2, 5, 8, 10, 18, 20, 28, 30 and 31.5 s, moving bar events at 1 and 2 s,
#   colour events at 1, 4, 7 and 10 s.
# - The receptive field size (rf_size) is plotted as a diameter in micrometres.
# - Its list of group names has 31 entries for 32 groups; the paper's text has the contrast-suppressed
#   ON type as G28 and the list has it at 27, so names from about 26 on are one place early. The
#   text's numbering is used here.
#
# Data the paper used:
# - Two-photon Ca2+ imaging (OGB-1, 7.8 Hz, 64 x 64 pixels, fields of 110 x 110 um, up to 9
#   neighbouring fields) of ganglion cell layer somata in ventral retina, ex vivo; mice of 4 to 8
#   weeks, either sex; wild type, PV (Pvalb-Cre), Pcp2-Cre and ChAT-Cre crossed with Ai9 tdTomato.
#   11,210 cells, 50 retinas.
# - Stimuli: full-field chirp; bright bar moving in 8 directions; alternating green and blue
#   full-field flashes of 3 s; binary dense noise (20 x 15 pixels of 40 um, 5 Hz, 5 min). In some
#   experiments also dark moving bars and stationary bars in 6 orientations (826 cells).
# - Per cell: soma area, position, receptive field, direction and orientation tuning, response
#   quality, full-field index, ON-OFF index, colour index, cluster and group.
# - Subsets: GAD67 and ChAT staining (1,584 cells), melanopsin (905), SMI-32 (1,912); retinal
#   orientation registered (3,830 cells, 12 retinas); PV-positive (173 cells, 24 retinas) and
#   Pcp2-positive (15 cells, 3 retinas).
# - Electrical recordings with dye filling and reconstruction (84 cells; 17 also imaged).
#
# Group numbers (G1 to G46) are the paper's. Where a criterion uses the groups it means the paper's
# own assignment, which the paper says it makes available ("clustering and grouping results"),
# not a new clustering. The grouping used domain knowledge and manual steps, so it cannot be
# recomputed from the text.
#
# Points where the paper disagrees with itself or is unclear:
# - The receptive field quality index is described as "one minus the fraction of variance explained"
#   while its formula, 1 - Var(residual)/Var(map), is the fraction explained. Both are named as
#   readings where the 0.3 criterion is used.
# - The ON-OFF index text calls both 400 ms windows "of the OFF response"; the first is read as the
#   ON response, to the leading edge.
# - Clusters are given as 72 (24 + 48), while the RGC, uncertain and AC clusters sum to 69, and SI
#   Data 1 is cited up to number 75, after the alpha cells were re-clustered.
# - Fig. E4b (receptive field against dendritic area, 18 cells) is cited for the method only; the
#   text states no result for it, so it has no claim.
#
# Tolerances: 10% of the reported value unless the criterion gives another reason.
schema_version: 2
paper: doi:10.1038/nature16468
claims:
- id: dataset-size
  statement: The dataset comprises light responses of 11,210 cells of the ganglion cell layer from
    50 retinas.
  source: Results, A probabilistic clustering framework, paragraph 1; Extended Data Fig. E2d
  quote: Since the dataset (11,210 cells, n =50 retinas
  expected:
  - quantity: cells recorded
    value: 11210
    tolerance: 1121
    unit: cells
  - quantity: retinas
    value: 50
    tolerance: 5
    unit: retinas
- id: cells-per-field
  statement: Each imaged field of 110 x 110 micrometres contained 80 +/- 20 somata of the ganglion
    cell layer.
  source: Results, Reliably recording from all RGC types, paragraph 1; Fig. 1a legend
  quote: we recorded up to 9 neighbouring 110 × 110 μm fields (at 7.8 Hz), each containing 80 ± 20
    GCL somata
  expected:
    quantity: mean number of cells per scan field
    value: 80
    tolerance: 20
    unit: cells
  criterion: The mean over scan fields of the number of recorded cells. The tolerance is the
    paper's own spread. The paper does not say whether 20 is a standard deviation; the standard
    deviation is reported.
- id: ventral-chromatic-preference
  statement: The recorded fields lie in the ventral retina, as shown by the mean chromatic response
    preference of each field.
  source: Results, Reliably recording from all RGC types, paragraph 3; Extended Data Fig. E1e
  quote: We performed recordings in the ventral retina, as verified by the mean chromatic response
    preference 21 , 22 of each imaged field
  criterion: The colour index of the Methods (Colour selectivity index), (max(green^2) -
    max(blue^2)) / (max(green^2) + max(blue^2)) in the 1,280 ms after onset of each flash, averaged
    over all cells of a field (Fig. E1e legend). With this sign, negative values mean a preference
    for blue. The text does not state which preference marks the ventral retina or give a threshold;
    a preference for blue is the reading, since the paper relies on the known excess of S-opsin
    there (its references 21 and 22). Reproduced when most fields have a negative mean index. Open is
    which index the figure averages, the readings being (a) the ON index, (b) the OFF index, (c)
    their mean. The Methods define both ON and OFF indices.
- id: immunolabel-counts
  statement: In the stained subsets, 522 of 1,584 cells were labelled for GAD67 or ChAT (96 for
    both), 18 of 905 were strongly melanopsin-positive, and 85 of 1,912 were SMI-32-positive.
  source: Results, Reliably recording from all RGC types, paragraph 4
  quote: were labelled for GAD67 and ChAT ( Fig. 1c ; n =522 of 1,584 cells; double-labelled
    ... n =18 of 905 cells). SMI-32 labelled a small set of GCL cells ( n =85 of 1,912 cells)
  expected:
  - quantity: cells labelled for GAD67 or ChAT
    value: 522
    tolerance: 52.2
    unit: cells
  - quantity: cells tested for GAD67 and ChAT
    value: 1584
    tolerance: 158.4
    unit: cells
  - quantity: cells labelled for both GAD67 and ChAT
    value: 96
    tolerance: 9.6
    unit: cells
  - quantity: melanopsin-positive cells
    value: 18
    tolerance: 1.8
    unit: cells
  - quantity: cells tested for melanopsin
    value: 905
    tolerance: 90.5
    unit: cells
  - quantity: SMI-32-positive cells
    value: 85
    tolerance: 8.5
    unit: cells
  - quantity: cells tested for SMI-32
    value: 1912
    tolerance: 191.2
    unit: cells
  criterion: Counts over all recorded cells with a value for the stain. The Methods rate staining
    from 0 (negative) to 4 (positive), and GAD67 from -2 (absent) to 2 (present); no cut is given for
    "labelled". Readings are (a) plotStamp.m, GAD67 > 0.5, SMI-32 > 0, melanopsin > 0; (b) only the
    highest rating present. ChAT is not in the code, and is taken as positive above 0 under (a). The
    522 can be read as cells positive for either stain or as cells positive for GAD67. Reproduced
    when all counts match under one reading, partially reproduced when the counts of at least one
    stain do.
- id: spikes-predict-calcium
  statement: In cells with Ca2+ and spikes recorded simultaneously (n = 17), the Ca2+ response
    estimated from the spike train closely resembled the measured one.
  source: Results, Reliably recording from all RGC types, paragraph 5; Fig. 1e2; Extended Data
    Fig. E1a to E1d
  quote: For all cells with Ca 2+ and spike activity recorded simultaneously ( n =17), Ca 2+ responses
    estimated from spike trains closely resembled measured Ca 2+ responses
  criterion: The Extended Data Fig. E1 legend gives the procedure. The Ca2+ event triggered by a
    single spike is averaged across 6 cells and its decay fitted with one exponential; binarised spike
    trains are convolved with it, and the mean nonlinearity is estimated from prediction against
    measurement. The prediction is compared with the measured response to the chirp (Fig. E1d). The
    paper gives no measure of resemblance and no number, and neither the Methods nor the code fixes
    one. The correlation between predicted and measured response is to be reported per cell; how high
    it must be is open.
- id: cluster-numbers-bic
  statement: Mixture of Gaussians clustering of the response features, with the number of clusters
    chosen by the Bayesian Information Criterion, gives 24 clusters for direction-selective (DS) and
    48 for non-DS cells.
  source: Methods, Clustering, paragraph 1; Extended Data Fig. E2a
  quote: This procedure resulted in 24 and 48 clusters for DS and non-DS cells, respectively
  expected:
  - quantity: optimal number of clusters, DS cells
    value: 24
    tolerance: 2.4
    unit: clusters
  - quantity: optimal number of clusters, non-DS cells
    value: 48
    tolerance: 4.8
    unit: clusters
  criterion: Methods, Feature extraction and Clustering. Features are 40 per cell, namely sparse PCA
    (SpaSM toolbox) of the mean chirp response (20 features, 10 non-zero time bins), the mean colour
    response (6, 10 bins), the moving bar time course (8, 5 bins) and its temporal derivative (4, 6
    bins), and regular PCA of the receptive field time course (2), each standardised across cells. DS
    cells (permutation test p < 0.05) and the rest are fitted separately with diagonal-covariance
    Gaussian mixtures by expectation maximisation, 1e-5 added to the diagonal, 20 restarts per
    cluster number keeping the largest likelihood, BIC = -2 log L + M log N with M = 81 C - 1.
    Open are (1) the optimum, read as (a) the minimum of the BIC or (b) the number after which 2 delta
    BIC is no longer above 6, which the paper says coincide well; (2) the cells clustered, read as (a)
    only those with quality index above 0.45 for the chirp or above 0.6 for the bar (Methods, Response
    quality index), or (b) all recorded cells, since the Fig. E2e legend shows clusters discarded by
    signal to noise after clustering; (3) the ridge penalty of the sparse PCA, which nothing fixes;
    (4) the range of cluster numbers searched, which must extend past the optimum.
- id: clustering-consistency
  statement: The clustering is stable against subsampling. Clusterings of 20 random selections of 90%
    of the cells were very similar to the original (mean median correlation of cluster means 0.96 for
    DS and 0.97 for non-DS cells).
  source: Methods, Clustering, paragraph 2; Extended Data Fig. E2c
  quote: On average, the clusterings obtained on the surrogate and the original dataset were very
    similar (mean median correlation
  depends_on:
  - cluster-numbers-bic
  expected:
  - quantity: mean over surrogates of the median cluster correlation, DS cells
    value: 0.96
    tolerance: 0.19
  - quantity: mean over surrogates of the median cluster correlation, non-DS cells
    value: 0.97
    tolerance: 0.01
  criterion: Methods, Clustering, paragraph 2. Twenty surrogate sets of 90% of the cells are fitted
    with the number of clusters found on the full set; each cluster mean is correlated with the most
    similar original cluster mean; the median over clusters is taken, then the mean over surrogates.
    Tolerances are the paper's standard deviations. A value above the expected range also supports the
    claim. The means are in the 40-feature space, the space of the fitted model. The features and
    cells carry the open points of cluster-numbers-bic.
- id: joint-clustering-misses-ds-types
  statement: Clustering all cells together, with direction and orientation selectivity indices, soma
    size and receptive field size added as features, gives similar clusters but fails to separate most
    DS types, except the ON-OFF DS cell.
  source: Methods, Clustering, paragraph 3
  quote: The identified clusters were very similar, but this strategy failed to identify most DS types
    as separate clusters, except for the ON-OFF DS cell
  depends_on:
  - cluster-numbers-bic
  criterion: The clustering of cluster-numbers-bic on all cells together, with DSi, OSi, soma size and
    receptive field size added (Methods, Clustering, paragraph 3). The paper does not say how a DS type
    is judged to be separate. The reading taken from its own rule for merging (Results, Direction and
    orientation selectivity, paragraph 1, where a DS cluster smaller than its non-DS match is not kept)
    is that a DS group is separate when a cluster has a majority of cells with direction p < 0.05 and
    most of its DS cells come from that group. Reproduced when this holds for G12 or G13 and fails for
    most of G2, G6, G16, G25, G26 and G29. The similarity of clusters is reported as the correlation of
    cluster means with the best match of the split clustering, as in clustering-consistency.
- id: gad-staining-separates-clusters
  statement: GAD67 staining separates most clusters into RGCs (30 clusters, mean staining below -0.2)
    and amacrine cells (26 clusters, above 0.2), with 5 in between and 8 with too few stained cells.
  source: Methods, Automatic identification of RGCs and ACs; Extended Data Fig. E2e2
  quote: Clusters with an average staining <−0.2 were labelled RGCs ( n =30 clusters), those with
    average staining >0.2 were labelled ACs ( n =26). Clusters with average staining in between those
    values ( n =5), or those that contained 6 or less cells with GAD67 information ( n =8)
  expected:
  - quantity: clusters with mean GAD67 rating below -0.2
    value: 30
    tolerance: 3
    unit: clusters
  - quantity: clusters with mean GAD67 rating above 0.2
    value: 26
    tolerance: 2.6
    unit: clusters
  - quantity: mean number of cells with GAD67 information per cluster
    value: 16.8
    tolerance: 10
    unit: cells
  criterion: Per cluster, the mean GAD67 rating (-2 absent to 2 present) over its rated cells, with
    clusters of 6 or fewer rated cells set apart (Methods). The tolerance on 16.8 is the paper's
    standard deviation. The paper's counts are of clusters before the alpha cells were re-clustered,
    and sum to 69. Readings are (a) the clusters before that step, (b) the final clusters (SI Data
    numbering up to 75). Reproduced when both cluster counts match under one reading.
- id: groups-46-rgc-32-dac-14
  statement: The clusters form 46 groups holding 7,982 cells (71.2% of all), of which 32 are RGC groups
    (5,024 cells, 62.9%) and 14 displaced amacrine cell (dAC) groups (2,958 cells, 37.1%).
  source: Results, A probabilistic clustering framework, paragraph 4; Extended Data Fig. E2f
  quote: This framework yielded a total of 46 groups ( n =7,982 cells, 71.2% of all cells, Extended Data
    Fig. E2f ), divided into 32 RGC groups ( n =5,024, 62.9% of grouped cells; including 4 groups, G
    29–32 , from “uncertain” clusters) and 14 dAC groups ( n =2,958, 37.1% of grouped cells)
  expected:
  - quantity: groups in total
    value: 46
    tolerance: 0
    unit: groups
  - quantity: RGC groups
    value: 32
    tolerance: 0
    unit: groups
  - quantity: dAC groups
    value: 14
    tolerance: 0
    unit: groups
  - quantity: cells in any group
    value: 7982
    tolerance: 798.2
    unit: cells
  - quantity: cells in RGC groups
    value: 5024
    tolerance: 502.4
    unit: cells
  - quantity: cells in dAC groups
    value: 2958
    tolerance: 295.8
    unit: cells
  criterion: Counts of groups and cells under the paper's own assignment, groups 1 to 32 being RGCs and
    those above 32 amacrine cells (plotStamp.m, plotOverview.m). The numbers of groups are exact, as
    they are the paper's central count and define the group numbering.
- id: dac-fraction
  statement: Displaced amacrine cells make up between 37.1% and 50.6% of grouped cells, the upper value
    if all "uncertain" groups are counted as dACs, which is within the expected range.
  source: Results, A probabilistic clustering framework, paragraph 4
  quote: The estimated fraction of dACs (between 37.1% and 50.6%, if including all “uncertain” groups) is
    within the expected range
  depends_on:
  - groups-46-rgc-32-dac-14
  expected:
  - quantity: dAC groups, share of grouped cells
    value: 37.1
    tolerance: 3.71
    unit: "%"
  - quantity: dAC and uncertain groups (G29 to G32), share of grouped cells
    value: 50.6
    tolerance: 5.06
    unit: "%"
- id: ds-and-nonds-groups
  statement: The 32 RGC groups comprise 24 non-DS groups (9 OFF, 12 ON, 3 ON-OFF) and 8 DS groups (2
    ON-OFF, 4 ON, 2 OFF).
  source: Results, A minimum of 32 mouse RGC types, paragraph 1; Fig. 2a to 2c
  quote: The identified 32 RGC groups comprised non-DS (9 OFF, 12 ON, 3 ON-OFF) and DS (2 ON-OFF, 4 ON, 2
    OFF) groups
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: The DS groups are G2, 6, 12, 13, 16, 25, 26 and 29 (Results, Direction and orientation
    selectivity, paragraph 1). Per RGC group, the share of cells with direction tuning p < 0.05
    (Methods, Clustering; plotStamp.m). The paper keeps a DS group apart when its DS cells are not
    outnumbered by the matching non-DS cells (same paragraph), so a DS group is read as one with a
    share above 50%. Reproduced when that holds for the eight and for no other RGC group; partially
    reproduced when the eight have the highest shares but the 50% line does not divide them from the
    rest. Polarity was assigned from the responses with domain knowledge, with no threshold given; the
    median ON-OFF index (Methods) of each group is reported beside its polarity and does not decide the
    outcome.
- id: known-types-accounted-for
  statement: The groups account for all known RGC types of the mouse retina, including three alpha types
    (G5, 8, 24), ON-OFF DS (G12, 13) and ON DS types (G16, 25, 26, 29), JAM-B (G6), W3 (G10) and the OFF
    suppressed-by-contrast cell (G31, 32).
  source: Results, A minimum of 32 mouse RGC types, paragraph 1
  quote: accounted for all known RGC types in the mouse retina 15 . This includes groups corresponding to
    three alpha types
  depends_on:
  - ds-and-nonds-groups
  - alpha-large-somata
  - g10-local-edge-detector
  criterion: The match to published types was made by the authors from response profile, soma size,
    staining and morphology, with no test. The part the paper's own measures can check is whether the
    named groups have the properties it gives for them, which is tested by the claims this one depends
    on (DS groups, alpha somata, G10). Reproduced when all three are reproduced, partially reproduced
    when one or two are. "All known types" is a comparison with the literature that these data cannot
    settle, and the notes must say so.
- id: fingerprint-group-sizes
  statement: The groups shown in detail comprise 80 (G8, transient OFF alpha), 68 (G9, OFF mini alpha), 44
    (G24, ON alpha), 113 (G23, ON mini alpha), 149 (G10, W3), 100 (G28, contrast-suppressed ON) and 162
    (G2, OFF DS) cells.
  source: Fig. 3a to 3d legend; Extended Data Fig. E6a, E6c and E6e legends
  inferred: The counts are spread over the legends of Fig. 3 and Extended Data Fig. E6; no one sentence
    states them together.
  depends_on:
  - groups-46-rgc-32-dac-14
  expected:
  - quantity: cells in G8
    value: 80
    tolerance: 8
    unit: cells
  - quantity: cells in G9
    value: 68
    tolerance: 6.8
    unit: cells
  - quantity: cells in G24
    value: 44
    tolerance: 4.4
    unit: cells
  - quantity: cells in G23
    value: 113
    tolerance: 11.3
    unit: cells
  - quantity: cells in G10
    value: 149
    tolerance: 14.9
    unit: cells
  - quantity: cells in G28
    value: 100
    tolerance: 10
    unit: cells
  - quantity: cells in G2
    value: 162
    tolerance: 16.2
    unit: cells
- id: groups-uniform-in-space
  statement: Cells of the individual groups are distributed uniformly across space.
  source: Results, A minimum of 32 mouse RGC types, paragraph 1; Fig. 2d
  quote: The allocation of cells to individual groups was uniform across space
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: The paper shows this by a map of one experiment (Fig. 2d, the experiment of Fig. 1a2) with
    RGCs coloured by group. It gives no measure or test, and neither the Methods nor the code has one.
    How uniformity is to be judged is open. Readings of the sentence are (a) no group is confined to
    part of the recorded patch, group shares being alike in its scan fields; (b) the cells of a group are
    spaced regularly, as in a mosaic. Reading (a) is the one the words "allocation ... uniform" best
    support.
- id: broad-types-consistent-across-experiments
  statement: The fraction of cells in broad response types is consistent across experiments.
  source: Results, A minimum of 32 mouse RGC types, paragraph 1; Extended Data Fig. E3e
  quote: the fraction of the population accounted for by broad response types was consistent across
    experiments
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: Per experiment with at least 198 cells, the percentage of cells in sets of groups (Fig. E3e
    legend). The text names no sets, which are only in the figure. Readings are (a) RGC and dAC; (b)
    OFF, ON-OFF, ON, DS, uncertain and dAC, from the headings the Results give (paragraph 1 of the same
    section and the Fig. E3 legend). An experiment is read as one retina. No measure of consistency is
    given and no code has one. The range and standard deviation of each percentage across experiments
    are to be reported; what counts as consistent is open.
- id: coverage-factor-mean
  statement: The average coverage factor (CF) across RGC groups is 2.0 +/- 0.7, consistent with published
    values for mouse RGCs of roughly 2 to 3.
  source: Results, A minimum of 32 mouse RGC types, paragraph 3; Fig. 2e; Methods, Calculation of coverage
    factor
  quote: The average CF across all RGC groups was 2.0 ± 0.7 (mean ± s.d. of Gaussian fit, Fig. 2e ), broadly
    consistent with reported CFs for mouse RGCs (roughly 2–3
  depends_on:
  - groups-46-rgc-32-dac-14
  expected:
    quantity: mean of the Gaussian fitted to the distribution of coverage factors over the RGC groups
    value: 2.0
    tolerance: 0.7
  criterion: Methods, Calculation of coverage factor. For each of the 32 groups, CF = n cells x median
    receptive field area / scan area, the median over cells passing a receptive field quality criterion
    of 0.3, the area that of the ellipse or circle whose diameter is 2 s.d. of the fitted Gaussian (Fig.
    2 legend), and the scan area the summed area of all 110 x 110 um fields. The tolerance is the
    paper's stated spread. The fitted s.d. and the plain mean and median are reported too. Open are (1)
    the correction of the cell count for 29% discarded and 8% unlabelled cells, read as (a) division by
    0.71 x 0.92, (b) multiplication by 1.29 x 1.08; (2) the correction of the scan area for 34.8%
    overhang, read as (a) multiplication by 1.348, (b) division by 0.652; (3) receptive field quality,
    read as (a) fraction of variance explained above 0.3, as the formula has it, (b) one minus that
    fraction below 0.3, as the words have it; (4) how the Gaussian is fitted, read as (a) least squares
    to a histogram of CFs, (b) maximum likelihood, after leaving out outlying groups or not ("most RGC
    groups", Methods).
- id: high-cf-groups-hold-several-types
  statement: Some groups have a CF well above 2, which suggests that they hold several types. The ON-OFF DS
    group G12 has a CF of 7.7, consistent with four types preferring different directions, and G17 has a
    CF of 7.
  source: Results, A minimum of 32 mouse RGC types, paragraph 3; Results, Direction and orientation
    selectivity, paragraph 4; Fig. 2e
  quote: has a CF of 7.7, consistent with 4 ON-OFF DS types ... included many preferred orientations,
    consistent with its CF of 7
  depends_on:
  - coverage-factor-mean
  expected:
  - quantity: coverage factor of G12
    value: 7.7
    tolerance: 0.77
  - quantity: coverage factor of G17
    value: 7
    tolerance: 0.7
  criterion: CFs as in coverage-factor-mean, under the same readings. Reproduced when both are within
    tolerance under one reading; partially reproduced when both are above 2 (the paper's line for groups
    of multiple types) and among the highest of the 32 without matching the values.
- id: more-than-32-types
  statement: The number of functional RGC types in the mouse is substantially above 32, likely as high as
    40.
  source: Results, A minimum of 32 mouse RGC types, paragraph 4
  quote: our CF analysis suggests that the number of unique functional RGC types in the mouse is
    substantially above 32, likely as high as 40
  depends_on:
  - groups-46-rgc-32-dac-14
  - coverage-factor-mean
  - high-cf-groups-hold-several-types
  criterion: An inference from the 32 groups and their coverage factors; the paper gives no calculation that
    yields 40. The part that can be tested is its premise (same section, paragraph 3), that there are 32
    RGC groups and that G12, G17 and G31, the groups it names as likely to hold more than one type, have
    a CF above 2. Reproduced when this holds under the readings of coverage-factor-mean, partially
    reproduced when it holds for one or two of the three. The number 40 is not tested.
- id: alpha-large-somata
  statement: Alpha cells (G5, G8, G24) have large somata, and the transient OFF and ON mini alpha cells (G9,
    G23) respond similarly but have smaller somata.
  source: Results, Example RGC types, paragraph 1; Fig. 3a to 3d; Extended Data Fig. E2g and E2h
  quote: These cells are characterised by their large somata ... For the transient OFF and the ON alpha we
    found similarly responding cells with smaller somata
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: Large means a soma area above 136 um^2, the mean plus 1 s.d. of the soma size distribution of
    cells in RGC and uncertain clusters (Methods, Identification of alpha-RGCs; Fig. E2g legend).
    Reproduced when the median soma area of G8 exceeds that of G9 and that of G24 exceeds that of G23,
    and the medians of G5, G8 and G24 are above 136 um^2; partially reproduced when the two differences
    hold but not all three medians. The correlation of the mean chirp and moving bar responses within
    each pair is reported for the similarity, for which the paper gives no measure. Soma size was used to
    form these groups, so agreement is expected by construction, and the notes must say so. The 136 um^2
    recomputed from the data is reported.
- id: mini-alpha-smaller-rf
  statement: Mini alpha cells have smaller receptive fields than the matching alpha cells, with median
    diameters of 280 against 306 um (G9 against G8) and 236 against 319 um (G23 against G24).
  source: Fig. 3 legend, a to d
  quote: Mini alphas have smaller RF diameters than classical alphas (median in μm, 95% confidence interval)
  statistics:
  - about: receptive field diameter, G9 against G8
    test: rank-sum test
    p: 0.01232
    n: 68 G9 and 80 G8 cells in the groups
  - about: receptive field diameter, G23 against G24
    test: rank-sum test
    p: 0.00026
    n: 113 G23 and 44 G24 cells in the groups
  - about: median diameter of G9
    ci:
      level: 0.95
      low: 270
      high: 293
      unit: um
  - about: median diameter of G8
    ci:
      level: 0.95
      low: 294
      high: 315
      unit: um
  - about: median diameter of G23
    ci:
      level: 0.95
      low: 218
      high: 256
      unit: um
  - about: median diameter of G24
    ci:
      level: 0.95
      low: 290
      high: 352
      unit: um
  depends_on:
  - groups-46-rgc-32-dac-14
  expected:
  - quantity: median receptive field diameter, G9
    value: 280
    tolerance: 13
    unit: um
  - quantity: median receptive field diameter, G8
    value: 306
    tolerance: 12
    unit: um
  - quantity: median receptive field diameter, G23
    value: 236
    tolerance: 20
    unit: um
  - quantity: median receptive field diameter, G24
    value: 319
    tolerance: 33
    unit: um
  criterion: Tolerances are the larger side of the paper's 95% confidence intervals. The diameter is 2 s.d.
    of the fitted Gaussian (Fig. 2 legend). Reproduced when the four medians are within tolerance and a
    rank-sum test gives p < 0.05 with the mini smaller in both pairs; partially reproduced when the
    direction and significance hold in at least one pair. The rank-sum test is read as two-sided. 0.05 is
    the level the paper uses elsewhere (Methods, Clustering), as the legend gives only p-values. Open is
    which cells enter, read as (a) all cells of the group, (b) those passing the receptive field quality
    criterion of 0.3 (Methods, Calculation of coverage factor), with both senses of the index as in
    coverage-factor-mean.
- id: alpha-smi32-positive-mini-not
  statement: Transient OFF and ON alpha cells are consistently SMI-32-positive while their mini counterparts
    are not.
  source: Results, Example RGC types, paragraph 2; Fig. 3f
  quote: Across our entire set of stained cells, transient OFF and ON alpha cells were consistently
    SMI-32-positive, while their respective mini counterparts were not ( Fig. 3f , p<0.01, generalised
    linear model, Methods )
  statistics:
  - about: SMI-32 staining (absent or present), alpha against mini, transient OFF and ON pairs
    test: generalised linear model (logistic regression)
    p: 0.01
    p_relation: "<"
    n: transient OFF 16 alpha and 3 mini cells, ON 6 alpha and 15 mini cells
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: Among cells with an SMI-32 rating, positive is a rating above 0 and negative 0 (plotStamp.m;
    the Methods rate 0 as negative). Logistic regression of staining on cell type (Methods, Identification
    of alpha-RGCs, Matlab fitglm with a binomial distribution). Reproduced when, for both pairs, the
    positive share is higher in the alpha and p < 0.01; partially reproduced when that holds for one pair,
    or both shares differ in this direction without significance. Open is the model, read as (a) one
    regression per pair, (b) one regression on all groups of Fig. 3f with contrasts for each pair. If a
    group is all positive or all negative the fitted coefficient diverges and its Wald p-value means
    nothing; the likelihood-ratio test of the same model is then shown and decides, as a deviation. The
    shares are given with 95% intervals from 1,000 bootstrap samples (Methods).
- id: sustained-off-alpha-moderate-smi32
  statement: The sustained OFF alpha (G5) is only moderately SMI-32-immunoreactive.
  source: Results, Example RGC types, paragraph 2; Fig. 3f
  quote: The OFF sustained alpha was only moderately SMI-32-immunoreactive
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: The share of SMI-32-positive cells in G5 (n = 14 rated cells, Fig. 3 legend), positive being
    above 0 (plotStamp.m), with a 95% bootstrap interval of 1,000 samples (Methods, Identification of
    alpha-RGCs). "Moderately" has no number in the text. It is read as (a) a share lower than in G8 and
    G24 and higher than in the other cells ("other", n = 957, Fig. 3f), or (b) the same order for the mean
    rating (0 to 4, Methods, Immunohistochemistry). Reproduced when the order holds under either.
- id: on-alpha-pv-positive-mini-not
  statement: ON alpha cells are PV-positive (16 of 26) while ON mini alpha cells are not (1 of 37).
  source: Results, Example RGC types, paragraph 2
  quote: ON alphas, unlike their mini counterparts, were PV-positive (n ONalpha =16/26 vs. n ONalpha-mini
    =1/37
  depends_on:
  - groups-46-rgc-32-dac-14
  expected:
  - quantity: PV-positive cells in G24
    value: 16
    tolerance: 1.6
    unit: cells
  - quantity: G24 cells with PV information
    value: 26
    tolerance: 2.6
    unit: cells
  - quantity: PV-positive cells in G23
    value: 1
    tolerance: 0.1
    unit: cells
  - quantity: G23 cells with PV information
    value: 37
    tolerance: 3.7
    unit: cells
  criterion: PV-positive is a value above 0, over cells that have a PV value (plotStamp.m). Reproduced when
    the four counts are within tolerance.
- id: alpha-mini-independent-mosaics
  statement: Alpha and mini alpha cells form independent mosaics.
  source: Results, Example RGC types, paragraph 2; Fig. 3a2 to 3d2
  quote: Finally, alpha and mini alpha types formed independent mosaics
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: The paper shows the somata and receptive fields of each type in one example experiment (that of
    Fig. 1a2). It gives no measure of a mosaic or of independence, and the Methods and code have none, so
    the test is open. Readings are (a) receptive fields of one type tile the patch with little overlap,
    while those of the two types overlap freely; (b) distances to the nearest cell of the same type are
    more regular than chance, and distances between types are not.
- id: mini-alpha-smaller-arbours
  statement: Transient OFF mini alpha cells (n = 2) stratify like transient OFF alpha cells (n = 5) but have
    smaller dendritic arbours, and the same holds for ON alpha and ON mini alpha cells.
  source: Results, Example RGC types, paragraph 2
  quote: Transient OFF mini alpha cells ( n =2) stratified similarly to transient OFF alpha cells ( n =5),
    but with smaller dendritic arbours, consistent with their smaller RFs
  criterion: Needs the reconstructed morphologies of the filled cells and their group. The text gives no
    arbour sizes and does not say how dendritic area is measured, and the number of ON cells is not given.
    Reproduced when the mean arbour area is smaller for the mini in both pairs and the depth profiles
    (Methods, Estimation of IPL stratification profiles) of the pair peak in the same sublamina;
    partially reproduced for one pair. The area is open, read as (a) the convex hull of the arbour, (b)
    another outline of the skeleton.
- id: g10-local-edge-detector
  statement: G10, the likely W3 or local edge detector cell, has small somata and receptive fields, responds
    poorly to full-field stimuli, and responds to moving bars with a burst at both the leading and the
    trailing edge.
  source: Results, Example RGC types, paragraph 3; Extended Data Fig. E6a and E6b
  quote: This type had small somata and RFs, and responded poorly to full-field stimuli. Instead, G 10 cells
    reliably responded to moving bars with a brisk burst at the leading and trailing edge
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: Compared with all RGCs, the reference in Fig. 2c ("Background-histograms demarcate all RGCs").
    Reproduced when, for G10, (1) median soma area and (2) median receptive field diameter are below the
    medians of all RGCs, (3) the median quality index for the chirp is below the RGC median and the
    median full-field index, (QI bar - QI chirp) / (QI bar + QI chirp), is above zero (Methods), and (4)
    the group's mean moving bar time course has a peak after each edge (bar events at 1 and 2 s,
    plotStamp.m; response windows of 400 ms, Methods, ON-OFF index). Partially reproduced when two or
    three hold. The paper gives no test for "small" or "poorly"; comparing medians is the reading, as the
    code marks each group's median on the population's density. Open is where the 400 ms windows start,
    read as (a) at the edge events of the code, (b) at the onset of the response.
- id: g11-reduced-leading-edge
  statement: G11 has response properties similar to G10 with a reduced leading-edge response, and may be a W3
    variant.
  source: Results, Example RGC types, paragraph 3
  quote: A second group, G 11 , had similar response properties with a reduced leading-edge response
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: Reproduced when the median ON-OFF index (Methods, the response to the leading edge against that
    to the trailing edge, 400 ms each) is lower in G11 than in G10, and the mean moving bar response to
    the leading edge is smaller in G11. Partially reproduced when one of the two holds. No test is given
    in the paper. The windows are open as in g10-local-edge-detector. The full-field index of both groups
    is reported for the similarity.
- id: g28-contrast-suppressed-on
  statement: G28 is a new contrast-suppressed ON cell type, which responds slowly to a full-field increase in
    light and is suppressed by temporal contrast.
  source: Results, Example RGC types, paragraph 4; Extended Data Fig. E6c and E6d
  quote: We found a new ON Sbc cell type (G 28 ), which responded slowly to a full-field increase in light level
    but was suppressed by temporal contrast
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: On the mean chirp response of G28, with the event times of plotStamp.m (bright step 2 to 5 s,
    frequency modulation 10 to 18 s, contrast modulation 20 to 28 s; the paper describes these parts in
    Methods, Two-photon Ca2+ imaging and light stimulation). Reproduced when the mean response during the
    step is above baseline and the response during the modulations is suppressed. Suppressed is read as
    (a) below the baseline, which is zero after the median of the first 8 samples is subtracted (Methods,
    Pre-processing), or (b) below the level just before each modulation (8 to 10 s and 18 to 20 s); and
    the modulation as the contrast part alone or both parts. "Slowly" has no measure in the paper; the
    time from step onset to the peak is reported for G28 and for G24, a fast ON type, and must be longer
    in G28 for the claim to be fully reproduced. That the type is new is a comparison with the literature
    and is not tested.
- id: g2-new-off-ds
  statement: G2 is a new OFF DS type. Like the other OFF DS group (G6, with the JAM-B cells) it responds weakly
    to ON and strongly to OFF light changes, but it does not co-stratify with the ChAT bands.
  source: Results, Direction and orientation selectivity, paragraph 3; Extended Data Fig. E6e and E6f
  quote: We found two OFF DS groups (G 2,6 ), with G 6 containing JAM-B RGCs 24 . These cells responded weakly
    to ON and strongly to OFF light changes ... we identified a new OFF DS cell (G 2 , Extended Data Fig.
    E6e,f ). This group did not co-stratify with the ChAT bands
  depends_on:
  - ds-and-nonds-groups
  criterion: Reproduced when, for both G2 and G6, most cells have direction tuning p < 0.05 and the median
    ON-OFF index (Methods) is below zero, and the response to the bright step of the chirp (2 to 5 s) is
    smaller than that to its end (5 to 8 s; times from plotStamp.m) in the group mean. Partially reproduced
    when this holds for one group. The stratification of G2 between the ChAT bands (Fig. E6e3) needs its
    reconstructed morphology; where that is not available, the notes say that this part was not tested.
    That G2 is new is a comparison with the literature and is not tested.
- id: ds-cells-share
  statement: The RGC groups contain 1,757 DS cells (35% of RGCs), and 70% of them fall into eight groups (G2,
    6, 12, 13, 16, 25, 26, 29).
  source: Results, Direction and orientation selectivity, paragraph 1; Extended Data Fig. E7a to E7d
  quote: Our RGC groups contained n =1,757 DS cells (35% of RGCs; Extended Data Fig. E7a–d ; Methods ). Most
    DS cells (70%) were sorted into 8 groups
  depends_on:
  - groups-46-rgc-32-dac-14
  expected:
  - quantity: DS cells in RGC groups
    value: 1757
    tolerance: 175.7
    unit: cells
  - quantity: DS cells, share of RGCs
    value: 35
    tolerance: 3.5
    unit: "%"
  - quantity: DS cells in the eight DS groups, share of DS cells
    value: 70
    tolerance: 7
    unit: "%"
  criterion: A DS cell has direction tuning p < 0.05 by the permutation test (Methods, Direction and
    orientation selectivity, and Clustering), over groups 1 to 32. The test projects the first
    direction component of a singular value decomposition of the 32 samples x 8 directions response
    matrix on exp(i alpha), and compares its length with 1,000 permutations of the trial labels. The
    paper's own p-value per cell (cell_dp in plotStamp.m) is used where it is given.
- id: dsi-does-not-separate-ds
  statement: The direction selectivity index alone does not separate significantly tuned from untuned cells;
    the index distributions of the two overlap substantially.
  source: Methods, Direction and orientation selectivity, paragraph 4; Extended Data Fig. E7c
  quote: the DSi distributions of significantly and not significantly direction tuned neurons show substantial
    overlap ( Extended Data Fig. E7c,d ). Therefore, a simple threshold as a DS criterion (e.g. DSi > 0.4)
    does not provide a good separation
  criterion: Cells are split by the permutation test at p < 0.05 and by the paper's example threshold, DSi >
    0.4. "Substantial" and "good separation" have no number in the paper. The registry's 10% convention is
    used, and is not the paper's. Reproduced when more than 10% of the significant cells have a DSi of 0.4
    or less, or more than 10% of the cells above 0.4 are not significant; both shares are given. Open is
    which cells the figure shows, read as (a) all recorded cells, (b) cells passing the response quality
    criterion (Methods, Response quality index), (c) cells in RGC groups.
- id: ds-groups-single-direction
  statement: Three DS groups largely prefer one direction of motion, backward for the transient ON DS group
    (G16), upward for the JAM-B group (G6) and forward for one sustained ON DS group (G25).
  source: Results, Direction and orientation selectivity, paragraph 2; Fig. 4a and Extended Data Fig. E7e
  quote: Three DS groups largely preferred one direction
  depends_on:
  - ds-and-nonds-groups
  criterion: In the cells whose retinal orientation was registered (n = 3,830 cells, 12 retinas), the
    preferred direction is the angle of the vector sum of the tuning curve (Methods, Direction and
    orientation selectivity). Per group, the circular histogram of preferred directions (Fig. E7e legend).
    No test or bin is given. Reproduced when, for each of the three groups, the circular mean lies within
    45 degrees of the stated direction, 45 degrees being the spacing of the eight bar directions;
    partially reproduced for one or two groups. The share of cells within 45 degrees of the mean and the
    mean resultant length are reported against those of G12, which is said to hold several directions.
    Open are (1) the cells, read as (a) those with p < 0.05, (b) all cells of the group; (2) the map from
    the retina to visual space, which is in Fig. 4c only and was not seen. The eye's optics invert the
    image, so upward motion in the visual field is ventralward on the retina and backward motion is
    nasalward; this is a standard fact used here, not a statement of the text.
- id: ds-groups-several-directions
  statement: The other DS groups respond to more than one direction. The two ON-OFF DS groups (G12, 13) contain
    the four classical subtypes, and G25, 26 and 29 include the three classical sustained ON DS types.
  source: Results, Direction and orientation selectivity, paragraph 2; Fig. 4a and Extended Data Fig. E7e
  quote: The other DS groups responded to more than one direction. The two groups of ON-OFF DS cells (G 12,13 )
    contain the four classical subtypes
  depends_on:
  - ds-and-nonds-groups
  criterion: Preferred directions and cells as in ds-groups-single-direction. The paper gives no method to
    count directions. Reproduced when the preferred directions of G12 and G13 together have cells in all
    four 90 degree sectors centred on the cardinal directions of the retina (dorsal, ventral, nasal,
    temporal), each with at least the 10% that marks a sizeable part (the registry's convention, not the
    paper's), and G2, G12, G13, G26 and G29 each have a lower mean resultant length than the least
    concentrated of G6, G16 and G25. Partially reproduced when one of the two holds. The histograms of
    G25, G26 and G29 are shown; the three classical sustained types have no stated directions here, so
    that part is described only.
- id: os-cells-share
  statement: There are 730 orientation-selective (OS) RGCs, 14.5% of RGCs.
  source: Results, Direction and orientation selectivity, paragraph 4; Extended Data Fig. E7d
  quote: we identified n =730 (14.5%) orientation selective (OS) RGCs
  depends_on:
  - groups-46-rgc-32-dac-14
  expected:
  - quantity: OS cells in RGC groups
    value: 730
    tolerance: 73
    unit: cells
  - quantity: OS cells, share of RGCs
    value: 14.5
    tolerance: 1.45
    unit: "%"
  criterion: An OS cell has orientation tuning p < 0.05 (plotStamp.m, cell_op), by the permutation test of
    ds-cells-share with exp(2 i alpha) (Methods, "assessed in an analogous way"). Open is whether cells that
    are also DS count, read as (a) all RGCs with orientation p < 0.05, (b) only those whose direction p is
    not below 0.05, since Fig. E7c and E7d colour DS and OS cells as separate sets.
- id: os-enriched-groups
  statement: Most RGC groups contain few OS cells, but G1, 14, 17 and 30 contain disproportionately more, about
    30% each.
  source: Results, Direction and orientation selectivity, paragraph 4; Fig. 4b and Extended Data Fig. E7f
  quote: While most RGC groups contained only few OS cells, G 1,14,17,30 contained disproportionately more (~30%
    each)
  depends_on:
  - os-cells-share
  expected:
  - quantity: OS share of G1
    value: 30
    tolerance: 5
    unit: "%"
  - quantity: OS share of G14
    value: 30
    tolerance: 5
    unit: "%"
  - quantity: OS share of G17
    value: 30
    tolerance: 5
    unit: "%"
  - quantity: OS share of G30
    value: 30
    tolerance: 5
    unit: "%"
  criterion: The share of OS cells over all cells of the group (plotStamp.m), under both readings of
    os-cells-share. The tolerance is 5 points because "~30%" is a value rounded to the nearest ten.
    Reproduced when the four shares are within tolerance and each is above the share over all RGCs;
    partially reproduced when all four are above the overall share but not all are near 30%.
- id: os-preferred-orientations
  statement: The (ON-)OFF OS cells (G14) are selective for vertical and horizontal orientations, whereas the ON
    transient OS cells (G17) include many preferred orientations.
  source: Results, Direction and orientation selectivity, paragraph 4; Fig. 4b
  quote: (ON-)OFF OS cells (G 14 ) were selective for vertical and horizontal orientations, whereas ON transient
    OS cells (G 17 ) included many preferred orientations
  depends_on:
  - os-enriched-groups
  criterion: In OS cells whose retinal orientation was registered, the preferred orientation is half the angle
    of the projection on exp(2 i alpha) (Methods). No test is given. Reproduced when the share of cells
    nearer to the vertical or horizontal axis than to a diagonal (within 22.5 degrees of an axis) is above
    50%, the share expected for uniform orientations, in G14 and is lower in G17 than in G14; partially
    reproduced when one part holds. The histograms of both groups are shown. Which cells count as OS
    follows the readings of os-cells-share. The orientation of the bar is at right angles to its motion,
    which does not change this measure.
- id: g17-diverse-to-other-bars
  statement: Additional experiments with dark moving bars and stationary bars reveal further functional diversity
    among G17 cells.
  source: Results, Direction and orientation selectivity, paragraph 4; Extended Data Fig. E7g to E7i
  quote: Additional experiments with contrast inversed moving and stationary bars ( n =826 cells) revealed further
    functional diversity in response to these stimuli among G 17 cells
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: Needs responses to dark moving bars and to bright or dark stationary bars in 6 orientations, flashed
    for 1 s (Methods, Two-photon Ca2+ imaging and light stimulation). The paper shows five example cells and
    no measure of diversity. Reproduced when, among G17 cells tuned (p < 0.05) to at least one bar stimulus,
    there are both cells tuned to bright but not to dark moving bars and cells tuned to stationary but not to
    bright moving bars, the two patterns the legend of Fig. E7g to E7i describes; partially reproduced for
    one of them.
- id: pv-line-many-types
  statement: PV-positive cells (173 cells in 24 retinas) fall into 20 functional groups, 14 of them with at least 3
    cells, more than the eight PV types described before.
  source: Results, Genetic and anatomical RGC types, paragraph 1; Extended Data Fig. E5b and E5d
  quote: PV- and Pcp2-positive cells were sorted into 20 (PV a-t ) and 6 (Pcp2 a–f ) groups ( Extended Data Fig.
    E5b–d ), with 14 and 3 of the groups containing n≥3 genetically-labelled cells, respectively
  depends_on:
  - groups-46-rgc-32-dac-14
  expected:
  - quantity: PV-positive cells
    value: 173
    tolerance: 17.3
    unit: cells
  - quantity: retinas with PV-positive cells
    value: 24
    tolerance: 2.4
    unit: retinas
  - quantity: groups with PV-positive cells
    value: 20
    tolerance: 2
    unit: groups
  - quantity: groups with at least 3 PV-positive cells
    value: 14
    tolerance: 1.4
    unit: groups
  criterion: PV-positive is a value above 0 (plotStamp.m). Open are (1) the 173, read as (a) all PV-positive cells
    recorded, (b) those in a group, since some were discarded for lack of response (Fig. E5a legend); (2) the
    groups, read as (a) RGC groups G1 to G32 (Fig. E5d relates them to RGC groups), (b) all 46 groups, (c)
    clusters, as some groups are split (8a, 8b). The 24 retinas are read as those of the PV line. Reproduced
    when the four numbers match, each under one reading, with (2) the same for both group counts. Partially
    reproduced when at least 9 groups have 3 or more cells, that is, more than the eight known PV types.
- id: pcp2-line-types
  statement: Pcp2-positive cells (15 cells in 3 retinas) fall into 6 functional groups, 3 of them with at least 3
    cells.
  source: Results, Genetic and anatomical RGC types, paragraph 1; Extended Data Fig. E5c and E5d
  quote: PV- and Pcp2-positive cells were sorted into 20 (PV a-t ) and 6 (Pcp2 a–f ) groups ( Extended Data Fig.
    E5b–d ), with 14 and 3 of the groups containing n≥3 genetically-labelled cells, respectively
  depends_on:
  - groups-46-rgc-32-dac-14
  expected:
  - quantity: Pcp2-positive cells
    value: 15
    tolerance: 1.5
    unit: cells
  - quantity: retinas with Pcp2-positive cells
    value: 3
    tolerance: 0.3
    unit: retinas
  - quantity: groups with Pcp2-positive cells
    value: 6
    tolerance: 0.6
    unit: groups
  - quantity: groups with at least 3 Pcp2-positive cells
    value: 3
    tolerance: 0.3
    unit: groups
  criterion: As in pv-line-many-types, with the same readings. The code has no cut for Pcp2; positive is read as a
    value above 0, as for PV. Reproduced when the four numbers match, partially reproduced when the cell count
    and one of the two group counts do.
- id: ipl-map-polarity-kinetics
  statement: The estimated dendritic depth map follows known principles. OFF groups (G1 to 9) mostly stratify in the
    upper half and sustained ON groups (G21 to 24, 27, 28, 30) in the lower half of the inner plexiform layer
    (IPL), and more transient groups (e.g. G1, 2, 8 to 10, 20) closer to its centre.
  source: Results, Genetic and anatomical RGC types, paragraph 3; Fig. 5
  quote: OFF (G 1–9 ) and sustained ON (G 21–24;27,28,30 ) groups mostly stratified in the upper and lower half of
    the IPL (ref 4 ) and groups with more transient responses closer to the centre
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: Methods, Estimation of IPL stratification profiles. For each reconstructed cell passing the response
    quality criterion (31 non-DS and 24 DS), its dendritic density depth profile is multiplied by the mean
    correlation of its chirp and moving bar responses with each group's mean, and by 0.9^(rank - 1); the maps
    are averaged over cells, each group's profile is divided by the mean profile of all included cells, then
    by its own maximum. A group's depth is read as (a) the peak of its profile, (b) its centre of mass; the
    paper gives no measure. Reproduced when more than half of G1 to G9 lie in the upper half and more than
    half of G21 to 24, 27, 28 and 30 in the lower half, and the mean distance from the IPL centre of G1, 2, 8,
    9, 10 and 20 is smaller than that of the other RGC groups; partially reproduced when one or two of the
    three hold. Open is the set over which the rank is taken, read as (a) groups ranked for each cell, (b)
    cells ranked for each group.
- id: ipl-map-jamb-exception
  statement: The depth map misplaces the JAM-B group (G6), predicting stratification mainly below the ChAT band,
    while the cells are known to stratify above it and do so in the paper's own examples.
  source: Results, Genetic and anatomical RGC types, paragraph 3; Fig. 5; Extended Data Fig. E9a
  quote: our prediction was for the JAM-B (G 6 ) to stratify mainly below the ChAT-band, while the cell is known to
    stratify above it, as it also does in our individual examples
  depends_on:
  - ipl-map-polarity-kinetics
  criterion: The map of ipl-map-polarity-kinetics. The text says "the ChAT-band" where there are two, and does not
    say which; readings are (a) the outer (OFF) band, (b) the inner (ON) band. The band depths are measured
    against blood vessel planes in other mice and are not printed. Reproduced when more than half of the G6
    profile lies below the band, and the reconstructed cells assigned to G6 have more than half of their
    dendritic density above it, under one reading; partially reproduced when one part holds.
- id: groups-span-polarity-and-locality
  statement: RGC groups broadly span response polarity and the preference for global against local stimuli.
  source: Conclusions, paragraph 2; Extended Data Fig. E10
  quote: RGC groups broadly span feature-dimensions such as response polarity and their preference for global vs. local
    stimuli
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: Per RGC group, the ON-OFF index and the full-field index (Methods; Fig. E10 legend), taken as the median
    over cells, the summary plotStamp.m marks. Neither the text nor the legend says how a group's value is
    formed (the mean is a variant) or what "broadly" means. Reproduced when both indices take values on both
    sides of zero across groups, with groups in at least three of the four quadrants of the two indices;
    partially reproduced when this holds for polarity alone. If the values of the full-field index are
    nearly all of one sign, the range is reported and the notes say so, since the code plots this index only
    from -0.2 to 1.
- id: few-groups-prefer-high-frequency
  statement: Temporal frequency selectivity is less balanced, with only a few groups preferring high frequencies, in
    particular among groups with low contrast preference.
  source: Conclusions, paragraph 2; Extended Data Fig. E10
  quote: Less balanced is the temporal frequency selectivity, with only a few groups preferring high frequencies, in
    particular for groups with low contrast preference
  depends_on:
  - groups-46-rgc-32-dac-14
  criterion: The Fig. E10 legend defines the indices as (Fj - Fk) / (Fj + Fk) of sparse PCA features of the chirp, with
    j = 12 and k = 9 for frequency and j = 17 and k = 15 for contrast, each feature first passed through a
    cumulative normal distribution. A group prefers high frequencies when its frequency index is above zero.
    Reproduced when fewer than half of the 32 groups do, and the share is smaller among groups with a
    contrast index below zero than among the rest; partially reproduced when only the first holds. The
    feature numbers refer to the paper's own feature set. If that set is available it is used. If it is not,
    the features are extracted again (cluster-numbers-bic) and matched by their time bins, which is open, read
    as (a) the same rank in time order, (b) a late against an early feature within the frequency part (10 to 18
    s) and within the contrast part (20 to 28 s, times from plotStamp.m).
EOF
python tools/claims_check.py claims/baden-2016.yaml paper/10.1038-nature16468.txt
grep -nE '—|[Rr]ather' claims/baden-2016.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/baden-2016.yaml'))['claims'];ids={c['id'] for c in d}
print(len(d),{k:sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')},[x for c in d for x in c.get('depends_on',[]) if x not in ids])
print([c['id'] for c in d if 'criterion' not in c])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/baden-2016.yaml';s=open(p).read()
a='''    time from step onset to the peak is reported for G28 and for G24, a fast ON type, and must be longer
    in G28 for the claim to be fully reproduced. That the type is new is a comparison with the literature
    and is not tested.'''
b='''    time from step onset to the peak is reported for G28 beside the other ON groups and does not decide
    the outcome. That the type is new is a comparison with the literature and is not tested.'''
assert a in s
open(p,'w').write(s.replace(a,b))
E
python tools/claims_check.py claims/baden-2016.yaml paper/10.1038-nature16468.txt; ls -la scripts | head -3; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/baden-2016.yaml` with 44 claims, and the quote checker reports 0 problems. The Supplementary Information was missing and I went ahead without it; please confirm that call.

## Text read
- **Paper:** the version of record (PMC4724341), with main text, Methods and the legends of Figs 1–5 and Extended Data Figs E1–E10. There was no PDF, so I saw no figures.
- **Supplement:** SI Data 1 and 2, SI Tables 1 and 2, the SI Discussion and the SI Videos were not supplied. Europe PMC returned an empty file, and PMC and Nature did not serve it.
- **Why I continued:** every number used in the claims is printed in the text I had. The gap is recorded in the file's opening comment.
- **Code:** the three Matlab plotting scripts the authors link. They settle the tuning and staining cut-offs, the stimulus event times and the group numbering. No code for clustering, receptive fields, coverage factor or statistics was among them.
- **Dataset:** I read only its title and description on Dryad.

## Counts

| | Claims |
|---|---|
| Total | 44 |
| With a quote | 43 (the other is marked `inferred`) |
| With statistics | 2 |
| With expected values | 18 |
| With a criterion | 41 (the other 3 rest on expected values alone) |

## Details the paper leaves open
Readings are named in each criterion unless noted.
- **Clustering:**
  - optimum taken as the BIC minimum or by the Bayes factor rule
  - all cells or only those passing the quality criterion
  - sparse PCA penalty and the range of cluster numbers searched (no readings to offer)
- **GAD67 cluster counts:** clusters before or after the alpha cells were re-clustered.
- **Coverage factor:**
  - how the 29%, 8% and 34.8% corrections are applied
  - the direction of the receptive field quality index, where the wording and formula disagree
  - how the Gaussian is fitted
- **Mini alpha receptive fields:** all cells or only those passing the quality criterion.
- **SMI-32 regression:** one model per pair or one joint model.
- **Orientation-selective cells:** with or without cells that are also direction-selective.
- **PV and Pcp2 counts:** all positive cells or grouped cells only; RGC groups, all groups or clusters.
- **Depth map:** peak or centre of mass, how the rank is taken, and which ChAT band is meant.
- **Preferred directions:** which cells enter. The map from retina to visual space is only in Fig. 4c, so I used standard eye optics.
- **No measure or threshold given:** uniformity across space, consistency across experiments, independent mosaics, and how closely predicted Ca²⁺ matches measured.

Two criteria use a 10% cut-off that is the registry's convention, not the paper's: `dsi-does-not-separate-ds` and `ds-groups-several-directions`. Both say so. Some other pass rules, such as comparing medians or requiring more than half, are my readings where the paper gives no test.

## Missing from the paper
- The sets of groups in Fig. E3e.
- The dendritic arbour sizes.
- The sparse PCA feature set that the Fig. E10 indices refer to by number.
- The calculation behind "as high as 40" types. That claim tests only its premises.

## End of run

20 turns, 6 minutes, $2.16 at API prices, result: success.
