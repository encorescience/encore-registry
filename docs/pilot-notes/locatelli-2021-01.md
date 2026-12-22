# locatelli-2021, Locatelli et al. 2021

No claim reproduced on the dataset; three were not reproduced and 27 blocked,
25 for missing data and two (`other`) because no eligible cell falls in their
class. Two outcomes rest on an assumption: `golgi-passive-properties`, that
the passive parameters come from the IV files the data descriptor names, and
`sepsc-frequency-poisson`, on a detector of spontaneous events whose settings
the paper does not give. The first verification round agreed with all 30
outcomes as they then stood, but found that the detector behind
`sepsc-frequency-poisson`, then blocked as `methods_underspecified`, counted
noise; with a new detector the claim became not reproduced. The second round
agreed with all 30, and nothing was proposed after it, so there was no third
round. It pins v1, the only version the notebook found, by a check the record
and the verifier call weak. The paper, Locatelli, Soda, Montagna, Tritto,
Botta, Prestori and D'Angelo (J Neurosci 41(15):3307-3319), records Golgi
cells in cerebellar vermis slices of GlyT2-GFP mice and reports their passive
properties, sEPSC rate and monosynaptic and disynaptic EPSC latencies under
mossy fibre stimulation, and then that theta-burst stimulation (TBS) from a
depolarized holding potential induces LTD and from a hyperpolarized one LTP,
that both need a postsynaptic Ca2+ rise, which is larger with TBShyp, and that
D-APV and mibefradil prevent LTP and nifedipine LTD. The claims were written
from the version of record without its figures, as the PDF could not be
rendered; the paper has no supplement and links no code, and the claims check
added a 30th claim, on the cells with isolated d-EPSCs. Only the passive,
sEPSC and latency claims could be tested, on few cells. From the IV files the
6 eligible cells give Rin 228 to 252 MOhm against 176.7 +- 10.8 and tau_vc 326
to 867 us against 246.4 +- 11.8, within tolerance in none of 20 combinations;
the -10 mV test step of the EPSC files, at 50 kHz, gives Rin less Rs of 187.41
MOhm in 3 cells, inside the bound of 187.5, which would make the claim
partially reproduced. The sEPSC rate is 3.02 Hz against 3.4 +- 0.3, 0.08 Hz
below the bound, while the detector recovers 0.90 of synthetic 20 pA events
and 0.64 of 10 pA ones, so the record calls the miss indeterminate and not
evidence against the paper; p(1) is 0.036, inside 0.04 +- 0.004. The 3
eligible EPSC cells are all multimodal, with a first narrow peak at 1.85 ms
against 2.04 +- 0.05 (two of the three cells individually within it), within
tolerance in none of 32 readings; none is an isolated m-EPSC or d-EPSC cell,
which at the paper's 26 of 119 has a probability of 0.48 for the first. Round
1 also found that the 1, 2 and 5 ms fit windows had not been run on the 50 kHz
test step, that no unfiltered latency reading was run and that the first
narrow peak was not checked for width; in reply all three were run or fixed,
and the IV source became an assumption. Round 2 found sentences the outputs
did not support, among them a tau_vc range for all 8 IV cells that held for
the whole-step fit only and a per-file range of 1.91 to 2.88 ms where the
output gives 2.79, which were corrected, and asked that the sEPSC notes set
the shortfall against the undercount, which they now do. The author's session
took about 40 minutes (10:38 to 11:18 UTC), and the notebook ran in 126 s at
first and in about 3 minutes after the first revision. The EBRAINS data proxy
returned an occasional HTTP 500, so the helper retries, and two early errors,
from pyabf's `headerText` and `np.fromfile` needing a file on disk, were
fixed; nothing failed in the final run.

The dataset holds 17 ABF files (8 IV and 9 EPSC, voltage clamp only) from 10
cells in 7 folders, against the paper's 119 cells, and none of the data behind
the paper's main findings is in it: no current-clamp recording, no TBS or 30
min follow-up, no drug perfusion (EGTA, BAPTA, D-APV, NBQX, mibefradil,
nifedipine), no Ca2+ imaging and no morphology, so the data behind 25 of the
30 claims are missing (major). The data descriptor and the archive's
description give the EPSC protocol as 5 pulses at 50 Hz, but every sweep of
the 9 EPSC files holds one stimulus (at 49.06 to 49.08 ms), with sweeps every
10 s, the 0.1 Hz single-stimulus protocol the paper describes. Two of the 10
cells, Subject05-B (-250 pA) and Subject06 (-303 to -405 pA), have a basal
current at -70 mV beyond the -150 pA limit at which the paper discarded
recordings, and the dataset does not say which cells the paper used. The IV
files are sampled at 20 kHz, where the Methods and the descriptor give 50 kHz,
so a 250 us time constant spans about five samples, and the series resistance
is 9.9 to 36.5 MOhm in the 6 IV cells and 3.7 to 27.8 MOhm in the EPSC files
against the paper's 7.8 +- 0.5, so the deposited cells may not be comparable
with the paper's sample. The folder date disagrees with the file headers in 5
of 7 folders, by 1 to 27 days; in Subject05, said to be one animal, cells C
and D were recorded the day after A and B, and Subject07's folder date may be
a padding error. The second channel of every file, 'leak1', is not described,
the IV files do not store the holding potential (-70 mV is implied only by the
protocol name "Iv-70s"), and no identifier links an IV file to the EPSC files
of the same cell (all minor). Three questions are put to the paper's authors:
how sEPSCs were detected and over which recordings, which recordings, step and
fit gave tau_vc and Rin, and whether latency was measured to onset or peak and
how a cell's peaks were classed. No question went to a reader.

The author's points on the protocol: it says a claim depending on a blocked
claim is blocked for the same reason, but not whether a block for having no
cell of a class carries over when the shared method ran, and
`fig1c-multimodal-latency` was tested with the reason as a deviation; it has
no rule for readings that measure noise; the EBRAINS guide does not cover ABF
files, which pyabf opens only from a path, so an in-memory reader was written;
there is no outcome category for no units of the class, so `blocked_by: other`
was used; and `measured` takes numbers only, so the missing fourth peak was
left out and explained in the notes.
