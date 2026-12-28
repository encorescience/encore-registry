# mccallum-2017 · claims · run 51963879488

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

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

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; grep -rIl "SPARC:48\|mccallum" . --exclude-dir=.git | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -rIl "SPARC:48\b\|mccallum-2017" . --exclude-dir=.git | head -20; ls papers/datasets/mccallum* && cat papers/datasets/mccallum*; ls claims | grep -i mccallum; ls claims | wc -l
```

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; grep -ln "archive: sparc" claims/*.yaml | head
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

[... 94 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-017-10639-w.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/sparc-48.yaml; head -40 claims/wang-2019.yaml; cat schemas/claims.schema.json
```

```
# Whether each paper SPARC:48 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: sparc
  id: '48'
date: '2026-12-26'
papers:
- doi: 10.1038/s41598-017-10639-w
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: checks
  reason: The archive says the paper describes the dataset, and the paper names no dataset.
# Claims for Wang, Morotti, Tapa et al. (2019), J Physiol, on SPARC dataset 212
# ("Sympathetic nerve stimulation of mouse and rabbit hearts").
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
[... 390 more lines not kept]
```

**Agent**

The text includes the Methods and the supplement. The Fig. 3d table exists only as an image, so I'll fetch that figure, along with the archive's title and description.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; cd $TMPDIR/fig
curl -sS -m 60 https://api.pennsieve.io/discover/datasets/48 | python3 -I -c "
import json,sys; d=json.load(sys.stdin)
for k in ('name','description','version','doi','tags','modelCount','externalPublications'): print(k,':',d.get(k))"
for n in 2 3 8; do curl -sSL -m 90 -o f$n.png -w "%{http_code} %{content_type} %{size_download}\n" "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-017-10639-w/MediaObjects/41598_2017_10639_Fig${n}_HTML.jpg"; done; file f*
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig
for n in 2 3 8; do
for u in "https://europepmc.org/articles/PMC5601469/bin/41598_2017_10639_Fig${n}_HTML.jpg" "https://pmc.ncbi.nlm.nih.gov/articles/PMC5601469/bin/41598_2017_10639_Fig${n}_HTML.jpg"; do curl -sSL -m 60 -o t$n.jpg -w "$n %{http_code} %{content_type} %{size_download}\n" "$u"; file t$n.jpg | grep -q JPEG && mv t$n.jpg f$n.jpg && break; done; done
[ -f f3.jpg ] || { curl -sSL -m 120 -o p.pdf -w "%{http_code} %{content_type} %{size_download}\n" "https://www.nature.com/articles/s41598-017-10639-w.pdf"; curl -sSL -m 120 -o p2.pdf -w "%{http_code} %{content_type} %{size_download}\n" "https://europepmc.org/articles/PMC5601469?pdf=render"; }
file *; python3 -I -c "import fitz;print(fitz.__doc__)"; which pdftoppm
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/ums; cd $TMPDIR/ums; git clone -q --depth 1 https://github.com/danamics/UMS2K r 2>&1 | tail -2; cd r && git rev-parse HEAD && git log -1 --format=%ad && find . -name "*.m" | grep -iE "default_params|rpv_|undetected|censored|gaussian_overlap|xcorr|ss_detect|plot_isi" | while read f; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/487117e2-eb8a-4dc6-aa04-56e513eb6eca/tool-results/bsaxunch6.txt

Preview (first 2KB):
07e99b11e12a874d044e1367e548baeeb63e507b
Wed Aug 20 04:53:51 2014 -0400
=== ./ss_default_params.m

function spikes = ss_default_params(Fs, varargin )
% UltraMegaSort2000 by Hill DN, Mehta SB, & Kleinfeld D  - 07/12/2010
%
% ss_default_params - initializes a spikes object with the default
%                     parameters
%               
% Usage:
%       spikes = ss_default_params(Fs, varargin )
%
% Description:  
%   This function creates an empty spikes object containing a params struc.
% There are 2 major categories.  All fields in SPIKES.PARAMS are related
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ums/r; for f in $(find . -name "ss_rpv_contamination.m" -o -name "rpv_contamination.m" -o -name "ss_undetected.m" -o -name "undetected.m" -o -name "ss_censored.m" -o -name "censored.m" -o -name "ss_gaussian_overlap.m" -o -name "pxcorr.m" -o -name "plot_xcorr.m" -o -name "ss_detect.m"); do echo "=== $f"; grep -v '^\s*$' $f | cut -c1-170 | head -115; done; grep -n "corr\|max_lag\|bin" ss_default_params.m
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/487117e2-eb8a-4dc6-aa04-56e513eb6eca/tool-results/boz2zdnw0.txt

Preview (first 2KB):
=== ./ss_detect.m
function spikes = ss_detect( data, spikes )
% UltraMegaSort2000 by Hill DN, Mehta SB, & Kleinfeld D  - 07/12/2010
%
% ss_detect - Detection of spikes in multi-channel data over multiple trials
%
% Usage:
%      spikes = ss_detect( data, spikes )
%
% Description:  
%     SPIKES = SS_DETECT_SPIKES(data, params) takes a matrix of data
%     and returns a spikes object containing the waveforms and spike times 
%     embedded in that signal.  This is determined by observing threshold
%     crossings on all channels.  The threshold can be determined in "auto"
%     mode (see below) where the user simply specifies how many standard
%     deviations should be used for threshold, or in "manual" mode where
[... 26 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/487117e2-eb8a-4dc6-aa04-56e513eb6eca/tool-results/boz2zdnw0.txt"
}
```

```
1	=== ./ss_detect.m
2	function spikes = ss_detect( data, spikes )
3	% UltraMegaSort2000 by Hill DN, Mehta SB, & Kleinfeld D  - 07/12/2010
4	%
5	% ss_detect - Detection of spikes in multi-channel data over multiple trials
6	%
7	% Usage:
8	%      spikes = ss_detect( data, spikes )
9	%
10	% Description:  
11	%     SPIKES = SS_DETECT_SPIKES(data, params) takes a matrix of data
12	%     and returns a spikes object containing the waveforms and spike times 
13	%     embedded in that signal.  This is determined by observing threshold
14	%     crossings on all channels.  The threshold can be determined in "auto"
15	%     mode (see below) where the user simply specifies how many standard
16	%     deviations should be used for threshold, or in "manual" mode where
17	%     the actual value is used.  All threshold crossings on any channel are 
18	%     events as long as they are not preceeded too closely be another 
19	%     event.  See SPIKES.PARAMS.SHADOW below. 
20	%
[... 674 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/mccallum-2017.yaml <<'EOF'
# Claims for McCallum, Sui, Qiu, Marmerstein, Zheng, Eggers, Hu, Dai & Durand (2017), Scientific
# Reports, on SPARC dataset 48 (same title, version 1, doi:10.26275/t4ng-2zm6).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record as open-access JATS from Europe PMC (PMC5601469), with main
# text, Methods, legends and Tables 1 and 2, and the text of the Supplementary Information PDF
# (Supplementary Figures 1 to 7), both in paper/10.1038-s41598-017-10639-w.txt. No PDF or image
# was supplied, and attempts to fetch the figures from the publisher, PMC and Europe PMC were
# refused, so NO FIGURE WAS SEEN. What only an image holds is therefore missing here: the table
# inside Figure 3d (firing rate of each group before, at the end of and after hypoxia, with
# standard deviations), and the plotted values of Figures 2a, 4, 5 and 8. No expected value
# below stands for them.
#
# Code: the paper links no code of its own. Its MATLAB clustering algorithm (fuzzy c-means) is
# described in the Methods and not published there. It names the public package UltraMegaSort2000
# (UMS2000; Hill et al., reference 41) and the functions of it that gave Tables 1 and 2. The
# copy at github.com/danamics/UMS2K, commit 07e99b11e12a874d044e1367e548baeeb63e507b, was read
# for what those functions compute and for the package defaults. The paper does not say which
# version or parameters it used. The package's default correlation bin (2 ms) and maximum lag
# (100 ms) are the ones in the paper's Figure 4 and Supplementary Figures 6 and 7.
#
# The dataset, by its title and description on the archive only: two CNT yarn electrodes in the
# rat glossopharyngeal nerve, 11 hypoxia challenges under isoflurane on days 7, 10 and 16 after
# implant, and the resulting neural activity. That is the experiment of Figures 3 and 4, Tables
# 1 and 2 and Supplementary Figures 6 and 7. The vagus recordings, the 10 week impedance and SNR
# series, stimulation thresholds, histology and bench tests are not in that description. The
# paper names no public archive for them ("available from the corresponding author on reasonable
# request"), so those claims keep the default `data`, for the author to block or test.
#
# Data the paper used. Adult male Sprague Dawley rats, 350 to 450 g, isoflurane.
# (1) Glossopharyngeal nerve (GPN): an anesthetized rat, two CNT yarns about 2 mm apart forming
#     one differential pair near the junction with the carotid sinus nerve. Hypoxia is a switch
#     from anesthetic gas to 90%/10% nitrogen/oxygen until blood oxygen saturation is 75%, then
#     back. 11 events in all, on days 7, 10 and 16; some recordings hold two events. The number
#     per day is not given. Six events are drawn in Figure 3d; the others took 10 s longer to
#     reach 75% and are left out of the figure but not of the statistics. "Experiments 1 and 2"
#     lack enough recovery data and enter only the comparison of before with end.
# (2) Vagus nerve: spontaneous activity up to 16 weeks (Figure 1f); gastric distension with 3 mL
#     saline, five times from day 40 to day 61 (Figure 5 shows day 48).
# (3) Impedance at 1 kHz over 10 weeks, 10 yarns in 5 rats. SNR over 10 weeks, 3 rats.
# (4) Sciatic stimulation thresholds, 10 fascicles in 5 rats to week 4, 2 rats at week 6.
# (5) Histology of a vagus nerve (7 days) and a GPN (138 days); bench tests of the yarn.
# Signals: Intan RHD2216, 20 kHz per amplifier, 100 Hz to 9 kHz; each differential channel is
# recorded on eight amplifiers in parallel (0 to 7, or 8 to 15). A push-button trigger on an
# analog input, 20 kHz, is high while the event (hypoxia) lasts.
#
# Common sorting method, called SORTING below (Methods, Post signal processing):
#   average the eight amplifier channels of the pair; 7th order zero-phase bandpass, 300 to 1000
#   Hz; spikes are local maxima above a user-specified threshold; 1.5 ms (30 samples) each side,
#   61 samples; PCA to 5 components; fuzzy c-means (MATLAB fcm) into two clusters (two groups,
#   Results). Group 1 is the cluster with the smaller amplitude (Discussion, "that group has
#   smaller amplitude, which is close to our threshold"), so labels do not use the response to
#   hypoxia. Cluster quality uses UMS2000 with its defaults (refractory period 2.5 ms, shadow
#   0.75 ms).
# Open in SORTING, with the readings to run:
#   Threshold, "user-specified", no value given.
#     T1  3.9 standard deviations of the filtered trace, the UMS2000 default (ss_default_params).
#     T2  per day, the threshold at which the undetected fraction of Group 1 (ss_undetected)
#         comes closest to Table 2 (0.1208, 0.1713 and 0.1472 on days 7, 10 and 16).
#   Unit of clustering.
#     S1  all recordings of a day together (quality metrics were "calculated for each day").
#     S2  each recording alone (Figure 3c shows "a single experiment").
#   The filter family is not given; Butterworth is a standard choice, said to be one. The seed
#   of fcm is the registry's.
# Firing rates, called RATES below (Methods, same section; Results, GPN, paragraph 2):
#   5 s averages before hypoxia (the 5 s ending at trigger onset, "immediately before the
#   onset"), at the end (the last 5 s before the trigger falls), and after 90 s of recovery.
# Open in RATES, with the readings to run:
#   Rate measure. R1  the mean over the 5 s of the rate from a 2 s sliding window, linearly
#                     interpolated (as the Methods describe).
#                 R2  the spike count in the 5 s divided by 5.
#   Recovery window. W1  the 5 s ending 90 s after the trigger falls ("end of the 90 second
#                        recovery time").
#                    W2  the 5 s starting 90 s after it ("after a 90-second recovery period").
#   The leading readings are T1, S1, R1 and W1. The others are run as well. When readings
#   disagree the protocol's rule for open details applies (docs/protocol.md, Reader, step 3).
#
# Left out: the statement that charge capacity is about 300 times that of platinum iridium
# (Discussion), which rests on a cited paper, and the authors' hypothesis that Groups 1 and 2 are
# baroreceptor and chemoreceptor activity, which they say is unproven. The paper gives the vagus
# distension implants as "up to 50 days" in one sentence and "40 to 61 days" in another.
schema_version: 2
paper: doi:10.1038/s41598-017-10639-w
claims:
- id: fig3c-two-groups
  statement: Glossopharyngeal nerve recordings during hypoxia hold two distinct groups of spikes,
    found on each of the three recording days (7, 10 and 16 days after implant), with few false
    positives from overlap between the clusters.
  source: Figure 3c; Results, Chronic recordings of glossopharyngeal nerve activity, paragraph 2;
    Discussion, paragraph 2; Tables 1 and 2
  quote: The data shown in Fig. 4 , Supplementary Figs 6 , 7 , and Tables 1 and 2 show that the two
    groups shown in Fig. 3 are distinct and repeatable over 3 recording days, up to 16 days
    post-implant.
  criterion: SORTING as set out in the opening comment (Methods, Post signal processing), under
    T1 and T2 and S1 and S2. Because fcm returns two clusters whatever the data, distinctness is
    judged by the paper's own measure of overlap, ss_gaussian_overlap of UMS2000 (Methods; Tables
    1 and 2), per day. The paper sets no limit for "distinct" or "small", so the limits are the
    largest values it prints and accepts, widened by 10% (false positives from overlap 0.0343,
    limit 0.0377; false negatives from overlap 0.0391, limit 0.0430). Reproduced when both groups
    are within both limits on all three days, partially reproduced on one or two days, not
    reproduced on none. The L-Ratio, which the Methods name as a guide to the number of clusters
    without giving a value, and the mean waveform of each cluster are reported.
- id: fig3d-group1-falls
  statement: The firing rate of Group 1 falls from before the onset of hypoxia to the end of the
    hypoxic event.
  source: Results, Chronic recordings of glossopharyngeal nerve activity, paragraph 4; Figure 3d
  quote: The Group 1 firing rate decreased significantly from before the onset of hypoxia to the end
    of the hypoxic event (p = 0.00036)
  statistics:
  - test: two-tailed, paired t-test
    p: 0.00036
    n: hypoxia events, 11 in total
  criterion: SORTING and RATES as set out in the opening comment (Methods, Post signal
    processing). Two-tailed paired t-test over events of the Group 1 rate before against the end,
    all 11 events (Results, paragraph 2, keeps the slower events and experiments 1 and 2 in this
    comparison). Reproduced when the mean falls and p < 0.05, the paper's threshold (Figure 3
    legend); partially reproduced when the mean falls and p is 0.05 or more; otherwise not
    reproduced. Run under T1 and T2, S1 and S2, R1 and R2. The mean rates and the change in each
    event are reported.
  depends_on:
  - fig3c-two-groups
- id: fig3d-group1-recovers
  statement: The firing rate of Group 1 rises again from the end of hypoxia to the end of the 90
    second recovery period.
  source: Results, Chronic recordings of glossopharyngeal nerve activity, paragraph 4; Figure 3d
  quote: that firing rate increased significantly from the end of the event to end of the 90 second
    recovery time (p = 0.0023)
  statistics:
  - test: two-tailed, paired t-test
    p: 0.0023
    n: hypoxia events with enough recovery data (11 in total, experiments 1 and 2 lacked it)
  criterion: As for fig3d-group1-falls, comparing the end of hypoxia with recovery, over the
    events with at least 90 s recorded after the trigger falls (Results, paragraph 2, says
    experiments 1 and 2 lacked it). Reproduced when the mean rises and p < 0.05; partially
    reproduced when it rises and p is 0.05 or more; otherwise not reproduced. Run also under W1
    and W2.
  depends_on:
  - fig3c-two-groups
- id: fig3d-group1-returns-to-baseline
  statement: The firing rate of Group 1 after recovery does not differ significantly from its rate
    before hypoxia.
  source: Results, Chronic recordings of glossopharyngeal nerve activity, paragraph 4; Figure 3d
  quote: However, the firing rate was not significantly different between the pre-hypoxia and
    post-recovery measurements (p = 0.34).
  statistics:
  - test: two-tailed, paired t-test
    p: 0.34
    n: hypoxia events with enough recovery data (11 in total, experiments 1 and 2 lacked it)
  criterion: A claim of absence, judged on the paper's test, the two-tailed paired t-test over
    events of the rate before hypoxia against the rate after recovery, at the 0.05 threshold of
    the Figure 3 legend, on the events used in fig3d-group1-recovers and under the leading
    readings T1, S1, R1 and W1. Reproduced when p is 0.05 or more, not reproduced when it is
    below. The mean difference with its 95% interval, and the result under the other readings,
    are reported.
  depends_on:
  - fig3c-two-groups
- id: fig3d-group2-rises
  statement: The firing rate of Group 2 rises from before the onset of hypoxia to the end of the
    hypoxic event.
  source: Results, Chronic recordings of glossopharyngeal nerve activity, paragraph 4; Figure 3d
  quote: the Group 2 firing rate increased significantly from before the onset of hypoxia to the end
    of the hypoxic event (p = 0.00019)
  statistics:
  - test: two-tailed, paired t-test
    p: 0.00019
    n: hypoxia events, 11 in total
  criterion: As for fig3d-group1-falls, for Group 2 and a rise. Reproduced when the mean rises and
    p < 0.05; partially reproduced when it rises and p is 0.05 or more; otherwise not reproduced.
  depends_on:
  - fig3c-two-groups
- id: fig3d-group2-recovers
  statement: The firing rate of Group 2 falls again from the end of hypoxia to the end of the 90
    second recovery period.
  source: Results, Chronic recordings of glossopharyngeal nerve activity, paragraph 4; Figure 3d
  quote: that firing rate decreased significantly from the end of the event to end of the 90 second
    recovery time (p = 0.0018)
  statistics:
  - test: two-tailed, paired t-test
    p: 0.0018
    n: hypoxia events with enough recovery data (11 in total, experiments 1 and 2 lacked it)
  criterion: As for fig3d-group1-recovers, for Group 2 and a fall. Reproduced when the mean falls
    and p < 0.05; partially reproduced when it falls and p is 0.05 or more; otherwise not
    reproduced.
  depends_on:
  - fig3c-two-groups
- id: fig3d-group2-above-baseline
  statement: After recovery the firing rate of Group 2 is still slightly higher than before
    hypoxia.
  source: Results, Chronic recordings of glossopharyngeal nerve activity, paragraph 4; Figure 3d
  quote: the firing rate at the end of the recovery period was slightly higher than the firing rate
    before the hypoxia was administered (p = 0.012)
  statistics:
  - test: two-tailed, paired t-test
    p: 0.012
    n: hypoxia events with enough recovery data (11 in total, experiments 1 and 2 lacked it)
  criterion: As for fig3d-group1-recovers, for Group 2, comparing the rate before hypoxia with the
    rate after recovery. Reproduced when the mean after recovery is higher and p < 0.05; partially
    reproduced when it is higher and p is 0.05 or more; otherwise not reproduced. "Slightly" is
    shown by reporting the difference beside the rise during hypoxia.
  depends_on:
  - fig3c-two-groups
- id: fig3-hypoxia-repeatable-days
  statement: The response to hypoxia, Group 1 falling and Group 2 rising, is the same on all three
    recording days over the 16 day period, so that hypoxic events can be identified from the
    recorded activity.
  source: Results, Chronic recordings of glossopharyngeal nerve activity, paragraph 5; Discussion,
    paragraph 2
  quote: This experiment was performed on three different days over a 16 day period with identical
    results, demonstrating the possibility of identifying hypoxic events from recorded neural
    activity in the glossopharyngeal nerve.
  criterion: SORTING and RATES as in fig3d-group1-falls. The paper gives no test per day and no
    detector, so "identical" is read as the same direction of change. For each day, the mean over
    its events of the end rate minus the rate before, for each group. Reproduced when Group 1
    falls and Group 2 rises on days 7, 10 and 16; partially reproduced when both hold on one or
    two days; otherwise not reproduced. The number of the 11 events in which each group, and both
    groups, change in the stated direction is reported.
  depends_on:
  - fig3c-two-groups
- id: table1-refractory-below-017
  statement: The false-positive fraction estimated from refractory period violations is below 0.17
    for both groups on all three recording days.
  source: Table 1; Discussion, paragraph 2
  quote: These values vary day-to-day, but the fraction of refractory violations is less than 0.17
    for both groups on all three days (Table 1 ).
  criterion: SORTING, S1, under T1 and T2. The fraction is the expected value returned by
    ss_rpv_contamination of UMS2000 (Methods, Post signal processing), per group and day, with the
    package defaults of 2.5 ms refractory period and 0.75 ms shadow, as the paper gives neither.
    Table 1 prints 0.1143, 0 and 0 for Group 1 and 0, 0.1646 and 0 for Group 2 on days 7, 10 and
    16. Reproduced when all six values are below 0.17; partially reproduced when four or five
    are; otherwise not reproduced.
  depends_on:
  - fig3c-two-groups
- id: table2-group1-more-undetected
  statement: Group 1, the group of smaller amplitude, has a larger fraction of undetected spikes
    than Group 2.
  source: Table 2; Discussion, paragraph 2
  quote: In Table 2 , we can see that Group 1 has a larger fraction of undetected spikes, which is
    expected since that group has smaller amplitude, which is close to our threshold.
  criterion: SORTING, S1, under T1 only, since T2 is set from the values this claim is about. The
    fraction is that of ss_undetected of UMS2000 (Methods), per group and day. Table 2 prints
    0.1208, 0.1713 and 0.1472 for Group 1 and 0, 7.15e-15 and 0.0021 for Group 2 on days 7, 10 and
    16. Reproduced when Group 1 exceeds Group 2 on all three days; partially reproduced on two;
    otherwise not reproduced. Thresholds of 3 and 5 standard deviations are shown as variants, as
    the fraction depends on the threshold.
  depends_on:
  - fig3c-two-groups
- id: table2-few-censored-overlapping
  statement: Both clusters have small false-negative fractions from censored spikes and from cluster
    overlap on all three days.
  source: Table 2; Discussion, paragraph 2
  quote: However, both clusters have a small fraction of censored and overlapping false negative
    events.
  criterion: SORTING, S1, under T1 and T2. The fractions are those of ss_censored and
    ss_gaussian_overlap of UMS2000 (Methods), per group and day. The paper sets no limit for
    "small", so the limits are the largest values in Table 2 widened by 10% (censored 0.0066,
    limit 0.0073; overlap 0.0391, limit 0.0430). Reproduced when all twelve values are within
    their limits; partially reproduced when at least half are; otherwise not reproduced.
  depends_on:
  - fig3c-two-groups
- id: fig4a-pc-stable
  statement: The two spike groups are separate in the first two principal components, and their
    positions there appear relatively stable over days 7, 10 and 16.
  source: Discussion, paragraph 2; Figure 4a; Supplementary Figures 6a and 7a
  quote: The two spike groups appear to be distinct across 3 days of recording (7, 10, and 16 days
    post implant), with the first two principal components appearing relatively stable across those
    days
  criterion: SORTING, S1, under T1 and T2. The paper judges this by eye from one plot per day and
    does not say whether the components were computed per day or on all days together. Readings
    are (a) components per day, with signs aligned to day 7, and (b) components from the spikes of
    all days together. "Stable" has no measure in the paper, and is read as each group keeping its
    place. The centroid of each group on each day, in the first two components, lies nearer to
    the same group's centroid on both other days than to the other group's. Reproduced when this
    holds for both groups on all three days; partially reproduced when it holds for at least three
    of the six group and day pairs; otherwise not reproduced. Scatter plots for the three days are shown.
  depends_on:
  - fig3c-two-groups
- id: fig4b-crosscorrelation-trend
  statement: The cross-correlation of the spike times of the two groups shows an upward trend where
    independent clusters would give a flat one (day 10).
  source: Discussion, paragraph 2; Figure 4b
  quote: The cross-correlation of spike times for the two groups shows an upward trend (Fig. 4b );
    usually independent spike clusters would show a flat cross-correlation.
  criterion: SORTING, S1, under T1 and T2, on day 10. Cross-correlation of Group 1 with Group 2 in
    2 ms bins (Figure 4 legend) over lags of -100 to 100 ms (the axes of Supplementary Figures 6b
    and 7b, and the UMS2000 default), with lag the Group 1 time minus the Group 2 time, as pxcorr
    called by plot_xcorr computes it. The paper gives no test for the trend. Reproduced when a
    linear regression of the binned rate on lag has a positive slope with p < 0.05; otherwise not
    reproduced. The order of the groups in the call is not stated, so a significant negative slope
    is reported as the same trend under the reverse order and counts as reproduced on that
    reading. Days 7 and 16 are shown as well.
  depends_on:
  - fig3c-two-groups
- id: fig4cd-refractory-day10
  statement: On day 10 the autocorrelations show a small number of refractory violations for Group 1
    and a slightly larger number for Group 2.
  source: Discussion, paragraph 2; Figure 4c and 4d; Table 1
  quote: The autocorrelation of spike times for each group (Fig. 4c,d ) shows a small number of
    refractory violations for Group 1 and a slightly larger number of refractory violations for
    Group 2.
  criterion: SORTING, S1, under T1 and T2, on day 10. Violations are inter-spike intervals within a
    group of 2.5 ms or less, the UMS2000 default, as in ss_rpv_contamination. "Number" can be read
    as (a) the count or (b) the estimated fraction of Table 1 (0 for Group 1 and 0.1646 for Group
    2). Reproduced when Group 2 exceeds Group 1 under either; otherwise not reproduced. The
    autocorrelations are shown in 2 ms bins over -100 to 100 ms.
  depends_on:
  - fig3c-two-groups
- id: methods-five-components
  statement: The first five principal components of the aligned spike waveforms hold more than 99% of
    their variance.
  source: Methods, Post signal processing of acquired neural recordings, paragraph 1
  quote: reduce the dimensionality of the spikes from 61 to 5 without any significant loss in
    information (greater than 99% of variance is maintained using the top 5 principal components)
  criterion: Averaging, filtering, detection and alignment as in SORTING, before clustering, under
    T1 and T2 and S1 and S2. PCA of the 61-sample waveforms, centred by sample as MATLAB pca does.
    Reproduced when the first five components hold more than 99% of the variance in every day's
    data (S1) or every recording (S2); partially reproduced when this holds in only some;
    otherwise not reproduced.
- id: snr-above-10db
  statement: In both the glossopharyngeal and the vagus nerve the signal-to-noise ratio of the
    recorded spikes stays above 10 dB for the duration of the implant.
  source: Discussion, paragraph 2; Methods, Impedance magnitude and signal-to-noise ratio
    measurements and analysis
  quote: In both nerves the signal-to-noise ratio was over 10 dB for the duration of the implant.
  criterion: SNR as in the Methods, the peak-to-peak voltage of a spike over the standard deviation
    of the trace between two time points with no neural activity, three spikes per amplitude group
    (High, Medium, Low) per recording session. The paper does not fix how a ratio becomes dB.
    Readings are (a) 20 log10 of the ratio, usual for voltages, and (b) 10 log10 of it. It does
    not fix the amplitude limits of the groups or which three spikes are used. Readings are (c)
    thirds of the distribution of peak-to-peak amplitude, with the three spikes nearest the median
    of each third, and (d) the two sorted groups of fig3c-two-groups, all spikes. The trace is the
    averaged and filtered one of SORTING, with the averaged but unfiltered trace as a variant, as
    the paper does not say which was used. The quiet stretch has no stated length; the longest
    interval between detected spikes in each recording is used. Reproduced when every group in
    every session is above 10 dB in both nerves; partially reproduced when this holds in one
    nerve only, whether the other fails or has no data, or in most sessions but not all; otherwise
    not reproduced.
- id: fig2c-snr-levels
  statement: Over 10 weeks the average SNR is 62.2 for high, 25.11 for medium and 11.20 for low
    amplitude spikes.
  source: Results, Chronic recordings of autonomic nervous system activity, paragraph 5; Figure 2c
  quote: For the three SNR groups high, medium and low, the average SNR was found to be 62.2 ± 2.5,
    25.11 ± 1.1 and 11.20 ± 0.2 (average ± std. dev.), respectively.
  expected:
  - quantity: average SNR, High group (ratio; tolerance is the paper's standard deviation)
    value: 62.2
    tolerance: 2.5
  - quantity: average SNR, Medium group (ratio; tolerance is the paper's standard deviation)
    value: 25.11
    tolerance: 1.1
  - quantity: average SNR, Low group (ratio; tolerance is the paper's standard deviation)
    value: 11.2
    tolerance: 0.2
  criterion: Three subjects over 10 weeks (Figure 2 legend; the nerve is not named). SNR as in
    snr-above-10db, as a ratio, without conversion to dB. The amplitude limits of the groups are
    not given, with readings (c) and, as a variant, limits at equal steps of amplitude. Reproduced
    when all three averages are within tolerance.
- id: fig2c-snr-stable
  statement: SNR is stable over the 10 week implant period, as the regression slope of none of the
    three amplitude groups differs significantly from zero.
  source: Results, Chronic recordings of autonomic nervous system activity, paragraph 5; Figure 2c
  quote: The results indicate none were significantly different from zero with P-values of 0.420,
    0.298 and 0.448 for the high, medium and low SNR groups, respectively.
  statistics:
  - about: slope of SNR over time, High group
    test: linear regression, two-tailed t-test on the slope
    p: 0.42
    n: three subjects
  - about: slope of SNR over time, Medium group
    test: linear regression, two-tailed t-test on the slope
    p: 0.298
    n: three subjects
  - about: slope of SNR over time, Low group
    test: linear regression, two-tailed t-test on the slope
    p: 0.448
    n: three subjects
  criterion: A claim of absence, judged on the paper's test (Methods, Impedance magnitude and
    signal-to-noise ratio), a linear regression of SNR on time after implant for each group and a
    two-tailed t-test of its slope against zero, on the sessions of all three subjects over 10
    weeks. No threshold is stated for it; 0.05 is used, as in Figures 3 and 8. Reproduced when no
    group has p < 0.05, not reproduced when any does. The Methods do not say what one point is;
    one mean per group, subject and session is used, with one point per spike as a variant. The
    slopes are reported.
- id: fig2b-impedance-stable
  statement: The impedance of the implanted yarns at 1 kHz, on average 17.8 kOhm, is stable over 10
    weeks, with a regression slope not significantly different from zero.
  source: Results, Chronic recordings of autonomic nervous system activity, paragraph 5; Figure 2b
  quote: The average impedance value over the 10 weeks was 17.8 ± 7.7 k-Ohms (average ± std. dev).
    Linear regression was performed on the data and a t-test was run on the regression line slope.
    The results determined the slope was not significantly different from zero (p = 0.428)
  statistics:
  - test: linear regression, two-tailed t-test on the slope
    p: 0.428
    n: 10 CNT yarns in five subjects
  expected:
    quantity: average impedance magnitude at 1 kHz over 10 weeks (tolerance is the paper's
      standard deviation)
    value: 17.8
    tolerance: 7.7
    unit: kOhm
  criterion: A claim of absence, judged on the paper's test (Methods, Impedance magnitude and
    signal-to-noise ratio), a linear regression of impedance on time after implant over the 10
    yarns and a two-tailed t-test of its slope against zero. No threshold is stated for it; 0.05
    is used, as in Figures 3 and 8. Reproduced when p is 0.05 or more and the average is within
    tolerance; not reproduced when p is below 0.05. One point per yarn and session is used, with
    weekly means as a variant, as the paper does not say which was fitted.
- id: fig2a-flexural-rigidity
  statement: The flexural rigidity of a 10 micron CNT yarn is an order of magnitude lower than that
    of a platinum-iridium wire of the same diameter, by gravity and by atomic force microscopy.
  source: Figure 2a; Results, Chronic recordings of autonomic nervous system activity, paragraph 5
  quote: In both cases, the flexural rigidity of the CNT yarn was found to be an order of magnitude
    less when compared to the PtIr wire
  criterion: The ratio of the mean flexural rigidity of the platinum-iridium wire to that of the
    yarn, for each method. The paper gives no number, and "an order of magnitude" is read as a
    ratio nearer to 10 than to 1 or 100 on a log scale, from 3.2 to 32. Reproduced when both
    methods give such a ratio; partially reproduced when one does.
- id: suppfig1a-conductive-flexible
  statement: Compared with platinum-iridium wires of the same diameter, the CNT yarns are 10 times
    more conductive and more flexible.
  source: Results, Chronic recordings of autonomic nervous system activity, paragraph 1; Figure 2a;
    Supplementary Figure 1a
  quote: Compared to platinum iridium wires of identical diameter, the CNT yarns are both 10 times
    more conductive and more flexible
  criterion: The paper's evidence for conductance is the impedance spectra of yarns and wires of 10
    micron diameter with 200 and 500 micron exposed (Supplementary Figure 1a). It gives no
    frequency for the factor of 10; 1 kHz, the frequency of its implant impedances, and the median
    over the measured spectrum are the readings. Reproduced when, under one of them, the impedance
    magnitude of the wire is 9 to 11 times that of the yarn (10% of the reported value) at both
    lengths; partially reproduced when the yarn is lower at both lengths by another factor.
    Flexibility is judged in fig2a-flexural-rigidity.
- id: suppfig5-no-triboelectric-noise
  statement: When the leads are vibrated or moved in saline, the CNT yarn electrodes keep a constant
    baseline without spike artifacts, while a commercial nerve recording implant shows large ones.
  source: Supplementary Figure 5a and 5b, legend
  quote: The CNT yarn baseline remains constant with no spike artifact while the Millar electrodes
    produce large spike artifacts from the motion.
  criterion: The paper shows two example recordings and no measure. Read as the standard deviation
    of each trace during movement over that at rest, with movement marked by the black trace of the
    figure. Reproduced when in both tests this ratio is within 10% of 1 for the yarns and above
    1.1 for the commercial electrodes. The measure is an assumption of this file.
- id: fig1f-vagus-16-weeks
  statement: Spontaneous multi-unit spikes are still recorded from the vagus nerve four months after
    implant, with amplitudes of 30 to 60 microvolts peak to peak.
  source: Figure 1f; Results, Chronic recordings of autonomic nervous system activity, paragraph 3
  quote: Spontaneous, multi-unit neural spike activity recorded using CNT yarn electrodes after being
    implanted in the vagus nerve for four months (Fig. 1f ) shows signal amplitudes ranging from
    30–60 µV peak-to-peak.
  criterion: The 16 week vagus recording, averaged, filtered and with spikes detected as in SORTING
    (Methods, Post signal processing), under T1 (T2 rests on glossopharyngeal data). Reproduced
    when spikes are detected and the 5th and 95th percentiles of their peak-to-peak amplitude lie
    between 27 and 66 microvolts (the reported range widened by 10% of each bound); partially
    reproduced when only the median does. The percentiles are a standard choice, as the paper does
    not say how the range was read.
- id: fig5-vagus-gastric-bursts
  statement: Gastric distension with 3 mL of saline is followed by intermittent bursts of vagal
    activity during and after the infusion, in each of five experiments from day 40 to day 61 after
    implant.
  source: Figure 5; Results, Chronic recordings of vagus nerve activity, paragraph 2
  quote: we observed intermittent bursting behavior (Fig. 5 ) during and after saline infusion into the
    stomach. These bursts appeared to occur randomly in response to the gastric stimuli, but were
    observed each of the five times the experiment was conducted over a 21-day span (40 to 61 days
    post-implant).
  criterion: The paper finds the bursts by eye and defines neither a burst nor a test. Rates are
    from the 2 s sliding window of the Methods, on spikes detected as in SORTING under T1. A burst
    is read as (a) a rate above the mean plus 3 standard deviations of the period before the
    infusion, or (b) a rate above the highest of that period. Reproduced when bursts occur during
    or after the infusion in all five experiments; partially reproduced in three or four;
    otherwise not reproduced. Both definitions are assumptions of this file.
- id: fig6-7-no-inflammation
  statement: Implanted nerves show no antigen-presenting immune cell response and no localized OSP
    expression in the vagus nerve after one week, and no localized neutrophil activity in the
    glossopharyngeal nerve after 138 days.
  source: Results, Chronic CNT nerve histology using CLARITY, paragraph 1; Figures 6b, 6c and 7a
  quote: Figure 6b shows no evidence of response from antigen-presenting immune cells (activated
    microglia) after one week. There is no significant localized expression of oligodendrocyte
    specific protein ... Similarly, Fig. 7a shows a lack of localized neutrophil activity
  criterion: Judged by eye in the paper from one nerve each, without a measure, a control nerve or a
    test. With the images, the stain intensity next to the yarn is compared with that of the rest
    of the nerve. The paper fixes no threshold, so the claim can be described from images but no
    rule for it comes from the paper.
- id: fig6-7-thin-encapsulation
  statement: A thin cellular layer surrounds the yarns, about 35.0 microns thick in the vagus nerve
    (7 days) and 31.7 microns in the glossopharyngeal nerve (138 days).
  source: Results, Chronic CNT nerve histology using CLARITY, paragraphs 1 and 2; Figures 6d, 7b and
    7c
  quote: thickness was estimated to be 35.0 ± 2.67 µm in the VN, and 31.7 ± 4.5 µm in the GPN
  expected:
  - quantity: encapsulation thickness, vagus nerve (tolerance is the paper's stated spread)
    value: 35.0
    tolerance: 2.67
    unit: um
  - quantity: encapsulation thickness, glossopharyngeal nerve (tolerance is the paper's stated
      spread)
    value: 31.7
    tolerance: 4.5
    unit: um
  criterion: The mean perpendicular distance from the Parylene-C structure to the rim of the
    capsule, seen as a change in DAPI or collagen I density, at several points along the electrode
    (Results, histology, paragraph 2). Reproduced when both means are within tolerance.
- id: disc-thinner-than-other-implants
  statement: The encapsulation of the CNT yarn after 19 weeks (about 32 microns) is thinner than that
    reported for TIME (135 microns), thin-film LIFE (113 microns) and platinum-iridium LIFE (64.3
    microns) electrodes.
  source: Discussion, paragraph 3
  quote: the cellular encapsulation observed in these CNT yarn experiments (~32 µm, 19 weeks
    post-implant) is smaller than the 135 ± 56 µm shown in the TIME electrodes 22 , the 113 ± 2.8 µm
    estimated for the thin-film LIFE, and the 64.3 ± 2.5 µm estimated for the PtIr LIFE 49 .
  criterion: The glossopharyngeal thickness of fig6-7-thin-encapsulation against the three values
    the paper cites from references 22 and 49, which are other groups' measurements. The paper
    makes no test. Reproduced when it is below 64.3 microns, the smallest of them.
  depends_on:
  - fig6-7-thin-encapsulation
- id: fig8-threshold-slope
  statement: The charge needed to activate the sciatic nerve branches rises slightly over six weeks,
    with a regression slope significantly above zero.
  source: Results, Chronic CNT yarn electrode stimulation charge thresholds, paragraph 1; Figure 8
  quote: Regression analysis revealed that the trend line had a small but statistically significant
    positive slope over the six week period (p < 0.05).
  statistics:
  - test: regression analysis, slope of the trend line
    p: 0.05
    p_relation: "<"
    n: ten thresholds in five rats through week 4, two rats at week 6
  criterion: Linear regression of threshold charge (nC) on week after implant, one point per
    fascicle and session as plotted in Figure 8 (legend), with a two-tailed t-test of the slope, as
    the Methods give for impedance. Reproduced when the slope is positive with p < 0.05; partially
    reproduced when positive with p of 0.05 or more; otherwise not reproduced.
- id: fig8-threshold-rise-week4
  statement: Charge thresholds are similar in weeks 1 and 2 and higher by week 4, much of the change
    coming from one wire pair of ten, which rises from 4 to 25 nC.
  source: Results, Chronic CNT yarn electrode stimulation charge thresholds, paragraph 1; Figure 8
  quote: The results across animals were fairly consistent, with similar thresholds from week 1–2
    followed by an increase in threshold by week 4. Much of this change could be attributed to a
    single wire pair (out of 10) with a threshold increasing from 4 to 25 nC.
  expected:
  - quantity: threshold of the outlying wire pair before the increase
    value: 4
    tolerance: 0.4
    unit: nC
  - quantity: threshold of the outlying wire pair after the increase
    value: 25
    tolerance: 2.5
    unit: nC
  criterion: The mean threshold over the ten pairs in weeks 1, 2 and 4. The paper gives no test of
    "similar" or of the increase. Reproduced when the change of the mean from week 1 to week 2 is
    smaller than the rise from week 2 to week 4, one pair rises from 4 to 25 nC within tolerance,
    and that pair accounts for at least half of the rise ("much of"); partially reproduced when
    only the first holds.
- id: disc-stimulation-16-months
  statement: Sixteen months after implant, two of four yarn electrodes tested still evoked twitches
    at about 20 nC, against about 70 nC for the other two, and three of the four had normal
    impedance (about 20 kOhm).
  source: Discussion, paragraph 4
  quote: Of the four CNT yarn electrodes tested, three had normal impedance (~20 k) while two elicited
    twitches at relatively low thresholds, roughly 20 nC, versus ~70 nC for the other two
    electrodes.
  expected:
  - quantity: charge threshold of the two electrodes with low thresholds
    value: 20
    tolerance: 2
    unit: nC
  - quantity: charge threshold of the other two electrodes
    value: 70
    tolerance: 7
    unit: nC
  - quantity: impedance of the three electrodes with normal impedance
    value: 20
    tolerance: 2
    unit: kOhm
EOF
python tools/claims_check.py claims/mccallum-2017.yaml paper/10.1038-s41598-017-10639-w.txt
grep -nE "—|–|[Rr]ather" claims/mccallum-2017.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/mccallum-2017.yaml'))['claims']
for k in('quote','statistics','criterion','expected'):print(k,sum(k in c for c in d))
ids={c['id'] for c in d};print([x for c in d for x in c.get('depends_on',[]) if x not in ids], sum('SORTING' in c.get('criterion','') for c in d))"
rm -rf $TMPDIR/fig $TMPDIR/ums; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mccallum-2017.yaml` with 30 claims. The quote checker reports 0 problems. **The main gap is that I could not see any figure**, so what exists only as an image is missing from the claims.

**Text read**
- I read the version of record (Europe PMC, PMC5601469): main text, Methods, legends and Tables 1 and 2.
- I also read the text of the Supplementary Information (Supplementary Figs 1 to 7).
- The paper links no code of its own. I read the public package it names for cluster quality, UltraMegaSort2000 (commit 07e99b1), for its metric definitions and defaults. The paper does not say which version or parameters it used.
- From the archive I read only the dataset's title and description.

**Counts**

| Field | Claims |
|---|---|
| Quotes | 30 |
| Statistics (11 p-values) | 9 |
| Criteria | 29 |
| Expected values | 5 |

The one claim without a criterion is settled by its expected values. By its description, the dataset holds the glossopharyngeal hypoxia experiment: 11 events on days 7, 10 and 16. That bears on 16 claims, plus the glossopharyngeal half of the SNR above 10 dB claim. The other 13 concern data not in that description: vagus, 10-week impedance and SNR, stimulation, histology and bench tests.

**Details the paper leaves open, with the readings named**
- **Spike threshold:** 3.9 SD (the package default), or the level that best matches Table 2's undetected fractions for Group 1.
- **Clustering unit:** all recordings of a day together, or each recording alone.
- **Firing rate:** the 2 s sliding-window rate averaged over 5 s, or a plain count over 5 s.
- **Recovery window:** the 5 s ending, or the 5 s starting, 90 s after hypoxia.
- **SNR:** 20 log10 or 10 log10 for dB, plus how the amplitude groups are divided and which spikes are used.
- **Principal components:** computed per day, or on all days together.
- **Cross-correlation:** the order of the two groups.
- **Refractory violations:** a count, or an estimated fraction.
- **Regressions:** what one data point is.
- **Vagal bursts:** no definition is given, so two are named.

Words such as "distinct", "small", "stable" and "identical" have no stated limits. The criteria take limits from the paper's own tables or state how the word is read. The rules for vagal bursts and triboelectric noise are marked as assumptions of the file. The histology claim has no decision rule, because the paper gives none.

**Missing from the paper as supplied**
- **Figure 3d's inset table:** it holds the firing rates with SDs, so the six rate claims rest on direction and p-value, with no expected rates.
- **Plotted values of Figs 2a, 4, 5 and 8:** no PDF was supplied, and the publisher, PMC and Europe PMC all refused my downloads. Supplying Figure 3 would let a second reader add the rates.
- **Events per day and exact n per test:** neither is stated.

## End of run

14 turns, 4 minutes, $1.49 at API prices, result: success.
