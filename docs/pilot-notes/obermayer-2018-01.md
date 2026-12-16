# obermayer-2018, Obermayer et al. 2018

No claim reproduced or partially reproduced: one was not reproduced and 23
were blocked, all for missing data. The one tested claim,
`fig8-human-putative-mc`, rests on assumptions: thresholds for sag, rebound
and accommodation (shown under main, lenient and strict settings), a cell with
these features and no excitatory output taken as a candidate interneuron, the
same channel in the two files of a cluster taken as the same cell, and rules of
the attempt for detecting connections, facilitation and time-locked IPSPs,
which the paper does not give. The first verification round agreed with all 24
outcomes, with fig8 then partially reproduced (weak). The second round agreed
with 23 and would have rated fig8 not reproduced, as the criterion's partial
clause most naturally refers to one cell carrying all four features; a second
revision may not change an outcome, so the author kept partially reproduced and
proposed not reproduced, and a third round reviewed that one claim and agreed.
It pins version v1. The paper, Obermayer, Heistek and colleagues, "Lateral
inhibition by Martinotti interneurons is facilitated by cholinergic inputs in
human and mouse neocortex" (Nature Communications 9, 4101), records up to four
cells at once in acute slices of mouse mPFC L5 and S1 L2/3 and of L2/3 temporal
cortex from five patients operated for epilepsy, and reports that cholinergic
input, by light or bath ACh, selectively enhances delayed disynaptic inhibition
between pyramidal cells through heteromeric nicotinic receptors that depolarize
Martinotti cells and advance and prolong their firing, without changing the
PC to MC and MC to PC synapses, and that in human cortex lateral inhibition
exists, grows with presynaptic frequency, is mediated by low-threshold spiking
interneurons with Martinotti-like features and is enhanced by ACh. The claims
were written from the version of record (Europe PMC) and the Supplementary
Information PDF; the paper links no code and gives its data as available on
request. The claims check found that in Fig. 3 and Fig. 9 the reported F
values look like the pair factor and that some printed p values do not follow
from them, and that the Discussion says human IPSP amplitude increased in ACh,
against Fig. 9. The dataset holds human recordings only, 26 ABF files from five
patients, so the 19 mouse claims are blocked; the verifier listed the archive
and found the same 28 objects. `fig7-human-lateral-inhibition` is blocked
because all 1884 pulse epochs command 15 pulses at 100 Hz, so the 50 and 150 Hz
means the criterion compares are not there; values from a liberal detection
rule at 100 Hz are given for context only. `fig9-human-ach-lateral-inhibition`
and the two `fig10e` claims are blocked because no file has a condition label
and none lasts more than 12.5 min, too short for a control period and a 15 min
wash-in. For fig8, 4 of 36 cells with a step recording show the intrinsic
features (1 strict, 6 lenient), in three of five patients, but under every
setting 0 candidates receive a facilitating input or are driven to fire; of 80
ordered pairs 13 are connected and 2 facilitate, both onto cells without the
features or without a step recording, and no time-locked IPSP is found in any
third cell. Round 1 found that postsynaptic spikes were not left out of the
EPSP measure (9.858 mV for H115_cell2 ch0 to ch1), that the one loop rested on
a weak control, that H115_cell2's channels swap between its files, and that
sag at -1000 pA in one protocol was inflated; in reply spike windows were left
out (1.490 against 2.750 mV), the loop control was judged by its own SD (z
-0.87, no loop), H115_cell2 was no longer matched and sag was measured down to
-250 pA, which removed the lenient candidate with a facilitating input. Round 2
found that the firing of H115_cell2 ch1 during the train was overstated and the
mouse claims miscounted as 18; the record now gives 0.82 APs per sweep in the
train window against 0.27 late in the same sweeps, an excess of 0.55. The
EBRAINS public-dataset endpoint returned 504 and 500 errors on several tries,
and the helper falls back to the dataset's public bucket, whose ETags match the
target list. The author's session took about 35 minutes, and the notebook ran
in 62 s, then 113 s and 106 s in the revisions.

The dataset holds only part of the paper's human data, a step recording and a
100 Hz connectivity recording per cluster: the 50 to 150 Hz trains of Fig. 7
and the ACh, DHbE and atropine conditions of Fig. 9 and 10 are not in it, and
neither are the mouse recordings of Fig. 1 to 6, which the title does not
promise (major). Nothing in the files or the descriptor says which channel is a
pyramidal cell or a Martinotti cell, though the dataset is about connections
between them, and 16 of 56 channels in the connectivity files hold no cell
(reading near 0 mV or clipped at +/-200 mV) without being marked (major).
H116_cell1_0001.abf is a second connectivity recording (protocol
Martinotti_Cell_Stim, 20 sweeps, 43 min before H116_cell1_0002.abf), not the
cell-properties recording the descriptor's naming says a _0001 file holds, so
that cluster has no step recording (minor). No identifier links a cell across
the two files of a cluster, and in H115_cell2, recorded 57 min apart, channel 1
holds a cell only in the connectivity file and channel 2 only in the step file
(minor). Presynaptic pulses are 2.5 nA (H118) and 3 nA (H119) in five
connectivity files, where the Methods and the descriptor give 2 nA (minor). The
baseline potential of 14 of 40 cells rises by 3 mV or more between the first
and last minute of a file (up to 11.7 mV, often in all cells of a cluster), and
no file says whether a drug was applied, so a wash-in cannot be told from drift
(minor). One question is put to the paper's authors: how human putative
Martinotti cells and disynaptic IPSPs were identified, and which recordings in
AXTS-EN0 are the cells of Fig. 8 and 10. The author asked a reader no
questions.

The author's points on the protocol: docs/archives/ebrains.md has no fallback
when the public-dataset endpoint fails; pyabf opens only file paths, which
clashes with streaming into memory, so the bytes were opened as an in-memory
file; it gives no guidance for claims that need cell types the dataset does
not label; its clock-check examples do not fit intracellular stimulation, and
the latency of driven APs to the command pulses was used instead; it has no
outcome for a claim whose criterion can be tested only in part, as fig7 at
100 Hz; and developing on a subset did not apply, as the whole 0.66 GB dataset
loads in under a minute.
