# masoli-2020, Masoli et al. 2020

Three claims reproduced on the dataset, one partially, four not reproduced and
twelve blocked, all for missing data; `fig8b-ppr-release-probability`, which
also needs the model's PPR/p curve (`with_inputs`), is counted apart and is
blocked for missing data, and the four claims on the published models (`data:
elsewhere`) are counted apart, with `fig6b-models-late-adaptation` and
`fig7b-potassium-current-adaptation` not reproduced,
`fig7a-cav22-ifc-correlation` blocked as `other` and `fig8cd-model-sfc-sn` as
`not_runnable`. One outcome, `fig1c-finitial-linear`, rests on an assumption,
the -20 mV spike threshold. Both verification rounds agreed with all 25
outcomes; the first verifier gave fig7a and fig8cd as blocked for missing data,
which the protocol does not allow for claims on data elsewhere, and the second
accepted the author's categories. Nothing was proposed after round 2, so there
was no third round. It pins version v1, the only version. The paper, Masoli,
Tognolina, Laforenza, Moccia and D'Angelo (Communications Biology,
doi:10.1038/s42003-020-0953-x), records cerebellar granule cells (GrCs) in
slices from 18 to 24 day old rats and reports that under 2 s current steps they
fall into non-adapting, adapting and accelerating subtypes, that k-means splits
the non-accelerating cells into three clusters, that the subtypes filter mossy
fiber (MF) input differently, that accelerating cells carry TRPM4-like
currents, and, in models, that Cav2.2 and K+ currents explain adaptation and
that release probability shapes the synaptic responses. The claims were written
from the version of record and its supplement; the paper's code link, a live
paper, holds no analysis code, only four optimized models and one example
recording per subtype. The dataset holds 29 of the paper's 63 cells with the
step protocol and 20 with the IV protocol, so only the excitability and passive
claims could be tested on it. The near-linear rise of f initial with current
reproduces at -20 mV on the three example cells pooled (R2 0.836, within 0.90 ±
0.09) and fails at 0 mV, the accelerating example's IFC peaks at 87.5% at 10
pA, and the subtypes' IFC converges at 20 pA, while their order at 10 pA holds
by construction. The subtype fractions are 17.9/64.3/17.9%, with the ordering
failing in every reading; 55% to 67% of cells fail the 500 ms bound; the
silhouette never selects k = 3 with all fractions in tolerance, so k = 3 has
to be imposed; and the accelerating cells do not form their own cluster. Of the
passive properties only Cm (3.17 pF) is within tolerance, which is not
evidence, as the fit does not resolve the fast transient in the 20 kHz files;
Rm is 1.55 GOhm in every variant against 1.1. In the four catalog models the
mild adapting model adapts more than the strong adapting one (IFC -94.1%
against -91.7% at 10 pA), and the K+ difference is 1.85 pA at the soma against
8 ± 0.8, though the upstroke difference of 7.05 mV is within range. Every MF,
EPSC, PPR, TRPM4 and immunofluorescence claim is blocked. Round 1 found that
the fit method biases Cm and Rs, that part (i) of fig3b holds by construction,
that no output showed the substituted model ids to be the paper's models, that
the strong adapting model's ISI ran to the end of the step, and that the EPSP
files' clamp mode and the models' mechanism lists were never printed; in reply
a synthetic test and a charge-integral variant were added, the live paper's
links and the catalog records were printed, the ISI was made a complete
interval, which changed the K+ differences but no outcome, and four questions
went to a reader in `questions/masoli-2020.yaml` (the 0 mV threshold, the
unscaled 8 ± 1 count, the circular part of fig3b and the 100 ms windows of
fig1-early). Round 2 found sentences the outputs did not support, among them
the run time and that leaving out one fit "changes little" when it moves Cm
out of tolerance, which were corrected, and the ABF reader was then checked
against pyabf, with a largest difference of 0. The author's session took about
2 h 25 min (08:54 to 11:18 UTC), and the notebook ran in 14 min at first,
about 9 of them simulating the models, and in about 18 min at the end (123 s
reading and 870 s simulating). The data proxy failed some requests at random,
so the loader retries, and `nrnivmodl` was not on PATH in the clean
environment, which was fixed.

The dataset holds part of the paper's recordings (major): 29 cells with the 2 s
step protocol of the paper's 63, 20 with the IV protocol, and no voltage-clamp
EPSC trains, TRPM4 recordings or images. Of the four example recordings the
live paper names, the mild adapting 101018_0012 (and its IV run 101018_0011) is
not in the dataset, though the live paper's bucket holds it, and the other
three are dataset files byte for byte, 18gen16_0005 as 180116_0005. The 15 EPSP
files hold 5 MF pulses at 50 Hz in 1.7 s sweeps, all in current clamp, as the
dataset's description says, and the paper's MF protocol (1 s of background at
5 to 80 Hz followed by 250 ms at 100 Hz, n = 26), on which all its SFC and S/N
results rest, is not in the dataset (major). In the step files the second
channel, 'leak1', is labelled pA but holds the membrane potential with an
offset of about -60, and the injected current is on no channel, only in the
protocol's epoch table; in the IV files 'leak1' is the current channel scaled
by 0.1, and neither channel is described (minor). The data descriptor gives
the recording temperature as 30 C and the ages as p18 to p25, where the paper
says 32 C and 18 to 24 days (minor). Of the paper's models only the four
optimized ones are public, under catalog ids other than those the live paper
gives, which return 404; the 150 models analysed for Figure 7a and the MF-GrC
synapse model are not deposited, the catalog zips hold no synapse, and the
models' cdp5_CR.mod does not compile under NEURON 9, so NEURON 8.2.7 was used.
Three questions are put to the paper's authors: how spikes were detected, as a
0 mV and a -20 mV threshold give different spike counts in 129 of 481 sweeps;
how Cm, Rm and Rs were derived from the fit, when 14 of the 20 IV files are
sampled at 20 kHz, too slow for the fast transient; and which k-means settings
and which rule for the accelerating cells were used.

The author's points on the protocol: a claim on data elsewhere whose data are
public nowhere cannot be blocked as `data_missing`, as the checker rejects it,
so `other` was used; it does not say whether a standard choice that the claims
file says should not change the outcome, and does (the 0 mV threshold), needs a
reader, and both readings were run with one adopted as an assumption and a
question for the authors; inputs must be pinned by a DOI or a commit, and the
model zips and the live paper's trace, in an unversioned bucket, were pinned by
MD5; its rule against writing files to disk conflicts with compiling NEURON
models, which were compiled in a temporary directory and recorded as a
deviation; and it does not say how to judge a criterion that refers to the
reading that reproduced another claim when none did, and every reading was run.

---

The paper's split of granule cells into non-adapting, adapting and accelerating subtypes did not hold up in this data: the subtype fractions, stable early firing and a separate cluster for accelerating cells did not reproduce, and k-means found three clusters only when three were imposed. The near-linear rise of initial firing with current and the accelerating cells' peak in firing acceleration did reproduce, the first only under a spike threshold the paper does not state. The mossy fiber filtering, synaptic and TRPM4 results could not be tested, as those recordings are not deposited; the dataset holds 29 of the paper's 63 cells. In the four published models, the adaptation order and the K+ current behind adaptation did not reproduce.
