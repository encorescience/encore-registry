# schnabel-2018, Schnabel et al. 2018

Ten claims reproduced on the dataset, four partially, two not reproduced and
eight blocked, all eight for missing data. One outcome, `fig4ab-single-units`,
rests on an assumption: that clusters 363 and 388, which the authors' code
excludes by hand, are left out, as this gives the paper's 85 and 59 units;
without the exclusion the early edge test gives p = 0.056. The first
verification round agreed with 23 of the 24 outcomes and gave
`fig2e-example-site` as not reproduced where the record had partially
reproduced; the author took it. The second round agreed with all 24 and rated
the `channeldepth.mat` finding critical where the record had major, which the
author took. Nothing was proposed after it, so there was no third round. It
pins version v1, the only published version. The paper, Schnabel, Bossens,
Lorteije, Self, Op de Beeck and Roelfsema, "Figure-ground perception in the
awake mouse and neuronal activity elicited by figure-ground stimuli in primary
visual cortex" (Scientific Reports 8, 17800), trains mice in touch-screen
chambers to detect a grating figure on an orthogonal grating and tests
generalization across size, position and phase, then records MUA, single units
and LFP with a 16-contact laminar probe in V1 of 4 awake mice (29
penetrations). It reports that figure and edge evoke more activity than the
background in the late window (80 to 300 ms) but not in the early one, that a
grey hole with no stimulus in the receptive field evokes a delayed response,
that the visual response (52 ms) precedes the edge (70 ms) and figure-ground
modulation (72 ms), a laminar profile of the modulation, and an extra current
sink in layer 2/3 from about 70 ms. The claims were written from the version of
record and its one-page supplement; the paper links no code, but the dataset
holds the authors' MATLAB code, which was used for details the paper and claims
file leave open and run as a variant. The seven behaviour claims and the
receptive field claim are blocked, as the touch-screen data and the RF mapping
are not deposited. The latencies (53.6, 70.7 and 74.6 ms), the hole response,
the single-unit claims (t values matching the paper to the first decimal, and
24 of 59 units with a significant hole response), the sustained and hole
responses by layer and the three CSD claims reproduce. Figure 3B is partial for
figure and edge: the late effects hold, but the early window is also
significant (figure t = 2.94, p = 0.0065, against the paper's p = 0.144; edge p
= 0.00049, against 0.058) under every reading, and for the edge under the
authors' code too (p = 0.0033), and the cause is not known. The laminar
figure-ground and edge claims are partial, as the layer effect holds and some
Bonferroni post hoc tests fail, while the authors' code gives the paper's
statistics exactly. The d' claim is not reproduced: per MUA site, as the
paper's text has it, d' is 0.652 for the edge and 0.245 for the figure against
0.79 and 0.31, and only the code's d' per layer of each penetration (0.796 and
0.304) falls within tolerance. At the example site of Figure 2E, figure >
ground fails Bonferroni (p = 0.17 and 0.2). Round 1 found that the early
comparisons of Figure 2E were not run under the paired reading, that the
deposited trials seemed not to be those behind the stored averages, that a
degenerate SNR reading was printed unflagged, that bootstrap ties were counted
in both tails, and that the later L5 sink of Figure 6A and the downward sink of
Figure 6D rested on clusters that merge; in reply the paired tests, tie rules,
cluster tables, a listing of the file variables and an excerpt of the authors'
code were added, and the stored averages turned out to be the deposited trials
after undocumented smoothing, so that finding was lowered from major to minor.
Round 2 found that `fig4ab-single-units` rests on the hand exclusions, that the
criterion of `fig5b-laminar-figure-ground` defines no partial outcome, and
README sentences that overstated what the authors' code reproduces, which were
corrected. The author's session ran from 19:21 to about 21:06 UTC, and the
notebook ran in 13.9 min at first, with peak memory 0.6 GB, and 12.4 min at the
end. Nothing failed.

`SUA/channeldepth.mat` and `MUA_LFP/channeldepth.mat`, described as the channel
depth information, apply each penetration's CSD alignment shift with the wrong
sign (critical): aligned as `MUA_LFP_analysis.m` does it, the depth of the
early background CSD sink varies across the 29 penetrations with SD 91.9 um
(unaligned 134.1), and with `channeldepth.mat` 208.5 um, so depths taken from
the file are off by up to about 540 um, enough to put contacts in the wrong
layer; `SUA_analysis.m` uses this file for the layers of single units. The
receptive field mapping, the checkerboard CSD used to align depths and the eye
traces used to reject trials are not deposited, though the data descriptor
says the repository holds the data of all penetrations used for the figures
(major), so Figure 3D cannot be tested and depth alignment and trial rejection
cannot be redone. The behavioural data of Figure 1 and Figure S1 are in no
public archive the registry reads (minor). The authors' code departs from the
Methods: it keeps channels with stored SNR above 3 where the Methods exclude
those below 2 and drops the last good channel before each gap, computes d' on
the layer-averaged trial signal of each penetration, uses a 100 um CSD spacing
against the Methods' 0.2 mm and runs L2/3 to 350 um; with these choices it
gives the paper's laminar figure-ground and edge statistics and its d' values.
It also excludes two clusters that pass the Methods' single-unit rules by hand
and fills a layer without valid channels with the mean of the other
penetrations, neither of which the paper mentions. The stored trial averages
are the averages of the deposited trials after an undocumented moving average
of about 11 samples (about 14 ms), and results differ with the choice (late
figure minus background 0.091 against 0.064 of the background maximum; minor).
The per-trial MUA and LFP begin 100 ms before onset, so the Methods' 200 ms
baseline cannot be taken (minor). Trial codes 1 and 2 (in all 29 penetrations)
and 11 and 12 (in 21) are described nowhere, nor are the units of the MUA, LFP
and PSTH (minor). 4.1% of trial-by-channel MUA records hold NaN samples, which
the descriptor does not mention (minor). Some sorted clusters are filed under
two or three channels with identical spike trains, and 21 clusters hold no
spikes in 0 to 300 ms, though no duplicate passes the single-unit rules
(minor). The paper's latency analysis uses 20 penetrations where 21 have all
four conditions, and which one was left out is not said. No questions were put
to the paper's authors or to a reader.

The author's points on the protocol: it covers only code the paper links, and
the authors' code deposited with the data, which the paper does not link, was
treated as the paper's code for details left open, with each use cited; it does
not say what decides when the claims file's readings agree but the authors' code
gives another outcome, and the readings' outcome was kept with the code shown
as a variant; it does not say how many bootstrap resamples to use under the
extra seeds, and 500 were used under the claim's seed and 200 under each other;
and it does not cover readings the claims file names that cannot be applied,
such as the 0 to 80 ms SNR reading, which was shown and left out of the
judgement.
