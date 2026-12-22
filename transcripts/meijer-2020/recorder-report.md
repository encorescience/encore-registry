I wrote both files and changed nothing else. This dataset has no entry in `targets/dandisets.json`; it is in `targets/ebrains.json`, where the `catalystneuro` field is empty, so the notes have no conversion sentence. I also took the paper's title from that entry.

# meijer-2020, Meijer et al. 2020

Twenty-four claims reproduced on the dataset, twelve partially, fourteen not
reproduced and none blocked; the two claims on the paper's network model, whose
code is in ModelDB 263992 (`data: elsewhere`), are counted apart and both
reproduced. 34 outcomes rest on an assumption about a method the paper leaves
open, and seven are marked seed sensitive. The first verification round agreed
with 49 of the 52 outcomes and gave `responsive-fraction-per-condition` as not
reproduced where the record had partially reproduced,
`fig5e-more-both-hit-neurons-in-al` as partially reproduced where it had not
reproduced, and `fig5e-fewer-visual-hit-neurons-in-al` as partially reproduced
where it had reproduced; the author changed the first and third to the
verifier's outcome and kept the second. The second round agreed with 51 and
would have rated `fig5f-audiovisual-reportability-stronger-in-al` partially
reproduced; the author kept reproduced, the outcome under the claim's own seed,
with the disagreement recorded, and nothing was proposed after it, so there was
no third round. It pins version v1. The paper, Meijer, Marchesi, Mejias,
Montijn, Lansink and Pennartz, "Neural Correlates of Multisensory Detection
Behavior: Comparison of Primary and Higher-Order Visual Cortex" (Cell Reports
31, 107636), images layer II/III neurons of V1 and the anterolateral area (AL)
with GCaMP6f while mice detect visual, auditory and audiovisual stimuli, and
reports that a sound lowers the visual detection threshold, that AL is more
sensitive than V1 to weak stimuli, that a tone modulates different neurons at
low and at high contrast, and that AL activity follows the behavioural report
more closely in audiovisual trials. The claims were written from the version of
record and its supplement; the analysis code is available only on request. All
claims could be tested, on six of the paper's nine mice. The behavioural benefit
reproduces (16.6 percentage points against 16.8), and a subthreshold stimulus in
the other modality lowers the threshold in all six mice, but the steeper slopes
miss significance (p = 0.059 and 0.062). AL neurons have lower neurometric
thresholds (median about 5.6% contrast against 13.0% in V1), while the stronger
AL response at 2 to 4% contrast, the stronger V1 response at 100% and the lower
AL decoder threshold hold in direction only (p = 0.74, 0.78 and 0.413). In AL no
more neurons are modulated by the tone than the 5% the rule passes by chance,
stimulus type is not decoded above chance after correction in either area, and
three reproduced claims on modulation (`fig4h-modulation-weaker-at-low-contrast`,
`fig4h-modulation-same-in-v1-and-al` and `fig4f-modulation-varies-with-contrast`)
are also met in 40, 37 and 33 of 40 runs with shuffled labels, so the record says
they are not evidence of the effects or compare mostly neurons chosen by chance.
Ten claims depend on the rule for a hit neuron, which the Methods word in a way
a label shuffle cannot meet; the author ran 64 readings. The main one, picked
after the readings had been run, is the only one that gives the paper's fractions
of both hit and responsive neurons. Under it
`fig5f-visual-reportability-stronger-in-v1` is not reproduced, though the
bootstrap rule of the Results gives it in four of five seeds, and
`fig5f-audiovisual-reportability-stronger-in-al` is reproduced in 22 of 100
further draws and partial in 69. The hit-miss decoding of Figure 5H reproduces
with all neurons over joined days, but the lead of V1 before the stimulus in
visual trials is lost within inferred days under every cut, and a lead of AL also
comes out of shuffled labels. Round 1 found that the notebook wrongly said no
reading gave both hit-neuron fractions, that the modulated populations are near
chance, and that the direction used by the decoders was an unstated choice; in
reply the main hit-neuron reading was changed, which with the other corrections
changed four outcomes, and shuffled-label controls and other cuts of the days
were added. Round 2 found text and outputs from different executions, as some
neurometric fits differ between processors, and a sentence on Figure 5H that was
too broad; both were corrected. The two notebooks took about 5.5 and 21.5 minutes
at first, and about 6 and 30 after round 1. One development run of the decoder
comparison hit a one-hour limit, so logistic regression and the random forest
were cut to fewer frames and neuron groups, and the EBRAINS proxy returned a
server error once, so the loader now retries.

The dataset holds 6 of the paper's 9 mice, with 5 of 8 V1 and 4 of 7 AL
recordings, and three mice with both areas where the paper has six; its data
descriptor describes 9 mice and does not say that some are left out (major). Each
file joins 9 to 16 separately recorded blocks of several recording days into one
trace, and no field marks where a block, session or day begins, so the days had
to be inferred from the noise profile of the blocks and the paper's exclusion of
sessions above 45% false alarms could not be applied as stated (major). Seven
fields, Orientation, NeuronSelect, ModFull, ModThreshold, DPv, DPa and DPav, are
not described; the last six are flags per neuron whose names suggest the authors'
selections of responsive, modulated and hit neurons (major). NeuronSelect marks
331 of 938 neurons, where the paper's rule for responsive neurons gives 272, 222
of them in both. The sound given as 90 dB is stored as 86.7 to 89.7 dB, and the
staircases leave the stated ranges, with sounds from 63.9 to 89.7 dB (stated 65
to 80) and contrasts from 0.2 to 29.1% (stated 0.5 to 15). In two of nine files
(sub6 V1, sub5 AL) audiovisual staircase trials are 33% of the trials where the
paper gives 25%, and SamplingFreq is 26.7 Hz in eight files and 25.35 Hz in one,
where the paper gives 25.4 Hz. The example code reads CSV files that are not in
the dataset, so it does not run on the deposited MATLAB files, and the descriptor
names a file experimental-methods_info.json that is not there (all minor). In the
paper, Figure 4G gives n = 8 mice for AL, which was imaged in 7, a signed-rank
test, which needs pairs, is named for V1 against AL neurons in Figure 4H, the
legend of Figure 5F and the Results describe different comparisons, and p < 0.001
for the paired test of Figure 2I cannot be reached with nine mice. Eleven
questions are put to the paper's authors: how the modulation index and its test
are defined, which rule makes a hit neuron, how the behavioural and the decoder
thresholds were read from the fitted curves, how responsive neurons were
selected, which trials and fits enter Figure 2A to 2E, how the responses of
Figure 5A and 5B were z-scored, which neurons and days enter Figure 5H, whether
neurons were selected again for the 300 ms window, how the stability of the
preferred direction was judged, and whether the decoders were built per direction
with neurons chosen on the decoded trials.

The author's points on the protocol: it does not say whether undocumented author
flags in a dataset can settle a method, and they were shown as variants only;
"reproduced under one reading" and "adopt one reading" pull apart, and the first
was applied to expected values and the second to tests; crossing the readings
gives up to 128 variants per claim, of which most were run and tallied; some
claims were too costly or too derivative for every reading, and `figs5eh` and
`figs4hk` name those left out; criteria may need sessions that the files do not
mark, and the days were inferred as an assumption with no session excluded from
the main results; some criteria for the absence of an effect have no partial
outcome and pass easily on small samples, so the smallest possible p was stated;
it does not cover claims that depend on another when no reading matches fully, and
the reading closest to the Results text was used at first; `seed_sensitive` does
not say whether a shift between not and partially reproduced counts, and it was
counted; and the record has no field for the reading that gave `measured`, which
went in the notes.

---

The paper's main findings held up only in part in this data, which has six of its nine mice. Sound improved visual detection, and neurons in area AL had lower contrast thresholds than V1 neurons, but the area differences in response strength and population decoding were not significant. Separate neuron groups modulated by sound at low and high contrast were not confirmed: in AL no more neurons passed the modulation rule, which the paper leaves unclear, than chance allows. The closer link of AL activity to audiovisual detection reproduced in part, but depends on how neurons signalling hits are chosen, which the paper describes inconsistently. The network model reproduced AL's stronger response to weak input and V1's to strong.
