# millman-2020, Millman et al. 2020, second attempt

Eleven claims reproduced on the dataset, three partially and ten not
reproduced, with none blocked; the six claims on the paper's network model,
run from its published code (`data: elsewhere`), are counted apart, with two
reproduced, three not reproduced and `fig5g-isn-transition-and-critical-weight`
blocked as `methods_underspecified`, and the link claim `manifest-sessions`,
that the dandiset holds the 35 VISp sessions of the code's manifest, is
reproduced. Three outcomes rest on an assumption:
`fig2d-vip-suppressed-by-contrast`, that the legend's family-wise error is
taken over each line's cells, `fig5i-gain-enhancement-low-input`, that the
change in the rates marks the critical VIP-to-SST weight, and
`fig5jl-pv-sst-ratio-robust`, on a rule for a discontinuous change. The first
verification round agreed with 21 of the 31 outcomes. In nine it gave not
reproduced where the record had partially reproduced, as those criteria have
no partial case, and the author took all nine; for `fig2d-vip-suppressed-by-contrast`
it gave not reproduced, as the legend reading had been run without the
legend's family-wise correction, and with that correction the author changed
the outcome from partially reproduced to reproduced. The second round agreed
with all 31, and nothing was proposed after it, so there was no third round.
This is the second attempt on the paper. A blind reconciliation with
millman-2020-01 found all seven of its findings still present and 13 outcomes
changed: eight only in label, where both attempts fail the same part and the
earlier one called it partially reproduced, `fig5g` by reading, and the four
GLM claims, which the earlier run had left out for time. It pins version
0.230223.1216, whose files are identical to those of 0.210902.2328. The paper,
Millman, Ocker, Caldejon et al., "VIP interneurons in mouse primary visual
cortex selectively enhance responses to weak but specific stimuli" (eLife
9:e55130), images six Cre lines (Vip, Sst, Cux2, Rorb, Rbp4, Ntsr1) in mouse
V1 under drifting gratings at six contrasts and eight directions, and reports
that VIP neurons respond to low contrast front-to-back motion and are
suppressed by high contrast, that SST neurons prefer high contrast, that
pyramidal contrast preference shifts with layer, that running enhances low
contrast responses, sparse GLM weights per line (Figure 4), and a network
model in which the VIP-to-SST connection raises pyramidal gain at weak input.
The claims were written from the version of record without a PDF, so values
shown only inside figures could not be read, and from the code at c7ddda1 and
2994d41, whose manifest and duplicate list are inputs to the attempt. The
responsive fraction (0.645 of 1495 cells), the low contrast preference of Vip
(0.941) and high contrast preference of Sst (0.968), the suppression of Vip by
high contrast (Vip 0.111 against 0.006 to 0.018), the Rorb mixture and four of
the six Figure 3 running claims reproduce; the Sst and Rorb running claims do
not. The Vip direction claims do not either: 24 of 34 responsive Vip cells
(0.706) peak at 5 or 10% and at 0, 45 or 315 degrees; the Vip bias is the
largest of the six lines but points to -26.3 degrees at 5%, outside the
criterion's 22.5; and 3 of 6 sessions lie within 45 degrees.
The layer progression holds in order, but Rbp4 (0.714) and Ntsr1 (0.811) stay
below the 0.9 the criterion sets for almost exclusively. In the GLM, Cux2 keeps
5 to 10 terms under every reading against 10.8 to 16.5, and statsmodels' fit
at maxiter 200, as the code calls it, has not converged. In the model the
pyramidal and PV gains peak at inputs 5.6 and 5.7, not at the VIP peak of 9.5,
the gain increase rises to scale 0.6 and then falls, and the rates change
first at a PV ratio of 0.97, not near 0.8; for `fig5g` four readings of the
garbled formula for G give different transitions, and only 30 sqrt(2/pi)
gives the figure's 54.0. Round 1 found the missing family-wise correction,
the untried fourth reading of G, a bifurcation rule too coarse for the grid, a
cell without events counted as responsive, the code's responsive cells not
run for several claims, and an unconverged GLM; in reply these were run or
fixed, and only `fig2d` changed beyond the labels. Round 2 found stale numbers
in four claims' notes, a README sentence on trial counts that the outputs
contradicted, and that the duplicate-ROI finding would be critical once its
check was a notebook output; the check was added and the finding raised to
critical, which no verifier has yet reviewed. The main notebook took 54 of its
60 minutes at first and the model notebook 16, and 3242 s and 1080 s at the
end; the DANDI API returned 503 for a while, so files are streamed from S3 by
blob id, and the first full run of the second revision failed on a missing
newline in an edited cell, which cost about an hour.

The files do not mark the ROIs imaged in an earlier session (critical): the
paper's code drops them with a list published only in its repository, 21 ROIs
in 4 sessions and 17 of the 80 Vip ROIs, so an analysis that pools sessions
counts 80 Vip cells where the paper has 63, and neither cell_id nor position
shows which ROIs are repeats. Session 795892214 is labelled VISp in its
imaging plane, but the manifest lists it as VISpm and the file's own subject
description reads VISpm, so a selection of V1 sessions by the files' metadata
takes it in (major). The epoch table's start_time and stop_time are described
as seconds but hold frame indices (minor). The two event series have no
description and are named against their content, `true_false_events` holding
the event magnitudes the code uses and `dff_events` a dense signal that
correlates 0.905 with DfOverF, and both are in lumens (minor). Running speed
holds values down to -880 cm/s and up to 395 cm/s and about 0.3% to 0.5% NaN
frames (minor), and the 720-trial sessions hold 11 to 15 trials of each
condition and 26 to 30 blank trials against the Methods' 15 to 24 and 30
(minor). In the paper and its code, the three sessions of mouse 765991985,
whose genotype carries both Cux2-CreERT2 and Camk2a-CreERT2, are kept under
Camk2a-CreERT2, so VISp session 789682189 is left out of the Cux2 analyses
without mention; the Methods give a squared-error GLM where the code fits a
Poisson likelihood that stops before convergence, so the number of non-zero
terms depends on the iteration limit; and the code's responsiveness test,
vector sum and session resampling differ from the Methods. Three questions are
put to the paper's authors: how the E-E stability of Figure 5g and 5j was
computed, how the bifurcation near 0.8 was identified, and which test and
family gave the fractions of Figure 2d.

The author's points on the protocol: a finding cell cannot be added after the
full run without running everything again; a claim with a range as its
expected value needs one measured number where the result is one count per
line, and the median of the three lines was recorded; five seeds on the
200,000-shuffle tests were too slow, so only cells near the threshold were
drawn again; editing a conclusion or `runtime_minutes` after the run forces
the entry to run again; and the harness left an empty
`entries/millman-2020/.claude/.cc-writes` directory that the session could not
remove.
