# zynudheen-2026, Zynudheen et al. 2026

Eight claims reproduced on the dataset, two partially, two not reproduced and
none blocked; the three model claims, which use no recorded data and were
simulated from the paper's printed equations and Table S1 (`data: elsewhere`),
are counted apart, and all three reproduced. Eight outcomes rest on an
assumption, most on the kernel the files describe for the authors' script
(alpha, standard deviation 20*sqrt(2) ms) and on the response test read as a
5 sigma crossing in 0 to 0.4 s (R(b)), and `figs2-kc-basal-ring-compound` on
"only during the compound" read as "in the compound condition". The first
verification round agreed with all 15 outcomes but raised problems that bore
on them; in reply no outcome changed, and the second round agreed with all 15.
Nothing was proposed after it, so there was no third round. It pins version
0.261207.1523; the other published version, 0.261207.1508, holds the same
assets with only the contributor order changed. The paper, Aliyam Veetil
Zynudheen, Nicolaidou, Groh, Dürr, Rössler and Strube-Bloss, "Form informs
function: innervation patterns of projection neurons correspond to response
profiles of mushroom body output neurons during olfactory-visual integration"
(Frontiers in Physiology), records 140 units from 43 restrained honeybees with
a tetrode in the ventral vertical lobe of the mushroom body during two lights,
two odours and two light-odour compounds, sorts them into unimodal light,
unimodal odour, bimodal and non-responsive MBONs, reports enhancement and
suppression of compound responses in bimodal and unimodal MBONs, that the
light latency dominates the compound latency in bimodal MBONs, and models the
circuit with A3d-MBON and A3v-KC inhibition. The claims were written from the
version of record and its supplement; no figure could be rendered, the paper
links no code, and the kernel width, the response test, the AUC window and how
the two stimulus sets enter the latency tests are left open. The unit and bee
counts reproduce (146 included units from 45 bees, and 140 in the 43 bees of
Table S2), and the depths match Table S2 for all 43 bees. The response
categories are not reproduced under any reading: the adopted one gives 24
unimodal light (17.1%), 37 unimodal odour (26.4%), 31 bimodal (22.1%), 38
non-responsive (27.1%) and 10 compound only, every R(b) reading gives 30 or 31
bimodal units against the paper's 15 to 18, and R(a) leaves 68 to 110 units
non-responsive. The compound responders are partial (2 of 4 counts), and so
the later claims are tested on 27 bimodal units where the paper has 15.
Enhancement and suppression in bimodal MBONs reproduce (18.5% of contrasts in
the band), as do both directions in unimodal MBONs, the unchanged light and
odour latencies of unimodal MBONs (p = 0.157 and p = 0.123) and light being
faster than odour (median 0.031 s against 0.174 s). The bimodal latency claim
reproduces only in 4 of 30 combinations of readings, at p = 0.0009 against the
criterion's 0.001, and rests on the kernel, R(b) and the own-element
selection. The unimodal contrast counts are partial (18, 20 and 26 against 17,
29 and 24), and the phasic claim fails as the tonic share is not higher with
an odour under the adopted kernel. Round 1 found that the claims file's
single-trial sigma variant had not been run, that R(b) lets chance crossings
through, that the selected groups match none of the paper's sizes, and that
the bimodal latency and odour latency outcomes rest on readings; in reply the
single-trial variant was run (118 to 137 of 140 units non-responsive), a
shifted-onset control showed that chance accounts for about 5 of the 31
bimodal units, a per-unit table found that in 22 of the 31 the weaker
modality's peak is at most 1.5 times the threshold, the either-compound
selection was added, under which the bimodal latency claim fails (p = 0.0030),
and the basal ring Kenyon cell's response after the compound's offset was
shown and became a question. Round 2 found sentences the outputs did not
support, among them that every reading gives 30 or 31 bimodal units and that
the stored rates give the same categories, which were corrected. The author's
session ran from 13:16 to about 15:30 UTC, of which an hour was lost when
`tools/entry.py check` hung on a regex that backtracks on a short tuple of
two-digit integers; the notebook ran in 481 s at first, with peak memory 0.45
GB, and 552 s after the first revision.

The dataset holds 45 bees and 146 units marked included_in_analysis, where the
paper analyses 140 units from 43 bees; bee038 (4 included units) and bee039
(2) are not in Supplementary Table S2, and nothing in the files or the
dandiset metadata says they are outside the paper's analysis (minor). Every
session presented eight stimuli, also green light and geraniol, in 80 trials
over 83 minutes, where the paper describes six stimuli, 60 trials and about
70 minutes; the files label the extra stimuli correctly (minor). The Methods
give a recording depth of 100 to 200 um, while Table S2 and the files give
108.3 to 226.1 um, with four bees deeper than 200 um. The rate computed from
the spike times matches the authors' stored rates at r = 0.9999, the stored
rates give nearly the same categories (24, 38, 31, 37 and 10), and no unit was
deposited twice. Four questions are put to the paper's authors: how a
response was detected, with the kernel width, the computation of sigma and
whether data_analysis_sample.m is the paper's script, over which window the
AUC was computed, how the two stimulus sets entered the latency tests and the
70 unimodal contrasts, and whether the model's basal ring Kenyon cell responds
after the compound's offset.

The author's points on the protocol: the checker's long-literal regex
backtracks exponentially and needs fixing; the protocol has one rule for
readings of an ambiguous number and another for open method details, which
the claims file names in one criterion, and "any reading" was applied to the
rows, sets and pairs and adoption as an assumption to the kernel, response
test and AUC window; it does not say whether the dataset's own description of
the authors' code can supply a method detail, which was used as the basis of
an assumption; `data: elsewhere` assumes another archive where the model
claims have no data, and the paper's equations were listed as an input by its
DOI; the rule that a mismatch between files and paper is about the data fits
poorly when the paper omits something, and it was followed; and it covers
only indirectly using an outcome such as 70% non-responsive units as evidence
against a reading.
