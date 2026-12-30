I wrote both files and changed nothing else; nothing is committed. `targets/dandisets.json` has no entry for ds005340. Its entry is in `targets/openneuro.json`, where `catalystneuro` is empty, so the notes leave out the conversion sentence. I took the paper's title from that entry too.

**`docs/pilot-notes/polonenko-2024-01.md`**

# polonenko-2024, Polonenko et al. 2024

Thirteen claims reproduced on the dataset, three partially and one not
reproduced, and none blocked; the six claims that also use outside data or
models (`with_inputs`) are counted apart, with four reproduced and two blocked,
`fig1b-ratio-as-in-previous-work` as `dataset_missing` and
`click-speech-gap-smaller-than-before` as `data_missing`. No outcome rests on an
assumption. The first verification round agreed with 22 of the 23 outcomes and
gave `fig3a-clicks-distinct-early-waves` as not reproduced where the record had
partially reproduced on an assumption; the author took it. The second round
agreed with all 23 and nothing was proposed after it, so there was no third
round. It pins version 1.0.4, where the paper cites 1.0.2; the two hold the same
data. The paper, Polonenko and Maddox, "Fundamental frequency predominantly
drives talker differences in auditory brainstem responses to continuous speech"
(JASA Express Letters 4(11), 114401), records the auditory brainstem response
(ABR) of 15 adults to clicks and to a male and a female narrator, each heard
at mean f0 of 123, 150 and 183 Hz, and reports that matching f0 removes much of
the difference between the talkers, that wave V becomes smaller and later as f0
rises, that clicks still give a larger and earlier wave V than speech, and that
modeled ABRs show the f0 effect but neither the small talker difference nor the
click latency change. The claims were written from the version of record and the
paper's code (commit 052235e), without the figures or the supplement. The
comparison with the 2021 recordings could not be tested, as Dryad asks for an
account's token, nor could the comparison of the click-speech gap with earlier
work, as neither cited study gives click and speech amplitudes on one scale. At
natural f0 the male/female wave V ratio is 1.786 against 1.80 ± 0.14, and
matching f0 removes 67 to 95% of the amplitude difference. The remaining
difference is 12.0 nV and -0.145 ms, against 16.3 ± 5.1 nV and -0.17 ± 0.03 ms,
both near the edge of tolerance. `fig3a-correlation-split-half` is partial
because the median at 183 Hz is 0.939 against 0.83 ± 0.083; with the code's
order of filters it would be reproduced under the code's own reading.
`fig3b-clicks-earlier` is partial because clicks lead by 0.424 ms against 0.35 ±
0.03, and `fig3b-click-slopes-similar` because the latency slope difference is
-0.00135 ms/Hz against 0.003 ± 0.001; neither can be traced to a cause without
the authors' wave V picks and the supplement. `fig3a-clicks-distinct-early-waves`
fails the registry's measure of distinctness, as the paper gives none, and the
record says this is not evidence against the paper. The modeled ABRs start from
the auditory nerve output stored in the dataset, and the best fit lies on an
edge of the paper's grid in five of six parameters, though a wider grid gives
the same trends. Round 1 also found that the code's order of filters changes
more than the trial weights, that the stored nerve output had not been compared
with a fresh run and that saturation was examined in one recording only; in
reply a new run on one click and one speech trial correlated with the stored
output at 0.9999, and all 15 recordings were checked. Round 2 listed twelve
statements that the outputs did not fully support, among them that the paper's
numbers follow the code's order, which were corrected. The author asked a reader
no questions. The notebook ran in 253 s at first, streaming about 20 GB, and in
under five minutes at the end. The one attempt to install the nerve model
package `cochlea` failed in the author's run, and it was compiled for the check
after round 1.

The findings on the data are all minor. One male_high trial of sub-02 holds 1.3
s of amplifier saturation (beyond 8000 µV) that no column or annotation marks,
though weighting by inverse variance removes its effect; the other saturated
stretches of that recording and those of sub-05 (295 s), sub-13 (0.11 s) and
sub-14 (0.01 s) lie outside the trials. The click trains of the two ears are
independent, where the paper says all stimuli were played diotically, and the
123 and 183 per s trains hold 122 and 182 clicks per s in each ear. The stored
auditory nerve output (`anm`) has no unit, no description of its two rows, its
scale factor (4.2767e-14) or its 1 ms shift, which can be read only from the
paper's code. The onsets in `events.tsv` are moved by 8 samples (0.8 ms) for the
tubing delay, which the README does not quantify and the paper gives as 0.9 ms.
The sidecars of all 15 recordings give the EEG reference as FCz, where the paper
records Fz against each earlobe, and `events.json` and the README name a file
pattern and a sidecar that are not in the snapshot. The authors picked wave V by
eye, and neither the picks nor a rule for them are in the paper, its code or the
dataset; two automatic rules agree on every outcome. In the paper's code, the
raw EEG is filtered at 1 to 2000 Hz and the ABRs at 150 to 2000 Hz afterwards,
where the Methods filter the raw EEG at 150 to 2000 Hz; the code's order gives
the published Wilcoxon statistics exactly (W = 10, 28 and 44, against 12, 50 and
34), so the published correlation tests come from it. `create_model.py` cannot
produce the modeled speech ABRs as deposited, and the loop in
`analysis_plotting.py` that prints the correlation medians has its labels
exchanged, though the text of the paper is right. In the paper, p < 0.001 is
printed for a slope difference of 0.32 ± 0.21 nV/Hz, which gives p = 0.13, and
the split-half median at 183 Hz is printed as 0.83, where the analysis that
matches the paper's test statistics gives 0.863. Two questions are put to the
paper's authors: whether the picked peaks can be added to the dataset, with the
latency windows used for waves I, III and V, and by what measure waves I and III
are more distinct for clicks.

The author's points on the protocol: it does not say what to do when the data
show that the published numbers came from the code and not the Methods, and the
Methods were kept as the main result with both reported; no block reason fits
public data behind a login exactly, and `dataset_missing` was used with the
Dryad dataset listed; the early-waves criterion does not say what a part-match
is, and the general definition was used at first, with the outcome marked as
assumed; it does not cover replacing a model run with output already stored in
the dataset, which was recorded as a deviation; the local-path check flagged the
text `trial's:\n` as a Windows path, and the label was reworded; and the checker
requires `notebook` and `output` on every tested outcome, which the protocol's
field list does not mention.

**`summaries/polonenko-2024-01.md`**

The paper's main findings largely hold up in this data: giving a male and a female narrator the same mean pitch (f0) removed 67 to 95% of the difference in wave V amplitude between their auditory brainstem responses. Wave V became smaller and later as f0 rose, and small talker differences remained, as reported. Clicks still gave a larger and earlier wave V than speech, but led by more than the paper reports, which cannot be explained without the authors' hand-picked peaks. Modeled responses showed the f0 effect and missed the small talker difference, as in the paper. Comparisons with earlier studies could not be tested, as the older recordings or comparable amplitudes were not available.
