# bezaire-2016, Bezaire et al. 2016

Twenty-three claims reproduced on the dataset, three partially, three not
reproduced and one blocked, for missing data; `gabaa-weight-300x`, which also
uses the model's parameter files on GitHub (`with_inputs`), is counted apart
and reproduced, with neurogliaform GABA-A weights 270.0 times higher against
300 ± 30. Nine outcomes rest on an assumption: `resources-4s` on equal memory
per process, `fig4a-theta-stable` on its criterion as written, whose in-band
test cannot fail, and seven (`fig4-pyr-theta-peak`, `fig6a-excitation-levels`,
`fig6b-muting-cell-types`, `fig6-supp1b-muting-frequency`,
`fig6e-single-ephys-profile`, `fig6f-converge-to-pv` and
`fig6g-all-pv-excitation`) on the code's reading of local cells and on the
electrode point 2000;500;120 for runs that record none. Before verification a
question to a reader, which radius and electrode point define the local cells,
was answered by adding each run's own MaxEDist and ElectrodePoint as reading
(ii) of open detail 4; on the re-run six claims moved from partially reproduced
to reproduced. The first verification round agreed with all 31 outcomes, and
so did the second; nothing was proposed after it, so there was no third round.
It pins `unversioned`, as sim-1 has no versions, with DOI 10.6080/K05H7D60 and
the MD5 sums of its checksums.md5. The paper, Bezaire, Raikov, Burk, Vyas and
Soltesz (eLife 5:e18566), simulates a full-scale model of the isolated rat CA1
in parallel NEURON, 338,740 cells driven by 454,700 afferent cells firing
independent Poisson trains, and reports that the network generates theta and
gamma oscillations on its own, that each cell type fires at its own theta
phase, and, from perturbations of afferent rate, cell types, connections and
synapses (Figure 6, Table 7), what theta depends on. The claims were written
from the version of record with the paper's analysis code (SimTracker) and
model code, and the dataset holds the simulation outputs, not recordings. The
4 s control of Figures 3 to 5 is not in sim-1, so the paper's own OSF run
ca1_centerlfp_long_exc_065_01 was used and listed under `inputs`. The cell
counts, all 99 entries of Table 1 and the nine Table 2 benchmark times
reproduce; the run's synapse total, 5.14159e9, equals the sum of Table 1, not
the 5.19e9 of the text. Theta at 7.81 Hz, its onset, gamma at the theta trough,
the Table 5 phases and the Figure 5 claims reproduce. `fig4d-gamma-71hz` is not
reproduced: the pooled spectra peak at 25.39 Hz and the LFP analog at 25.63 Hz,
and at most 4 of 8 interneuron types peak in range. `table5-firing-rates` is
not reproduced with 2 of 9 rates, and `table5-modulation` is partial with 8 of
9 levels using all cells. `fig6c-pyr-pyr-connections` is not reproduced, as
halving keeps 26.2% to 61.4% of control theta power against a bound of 25%, and
the run with the connections removed is missing; `fig6d-pv-vs-som-disinhibition`
is partial with 2 of 4 values. Every absolute power of Table 7 and Table 5's
levels and Rayleigh p-values come out only with 500 um around (2000, 500) um, a
variant. `resources-4s` is partial: the control took 12.53 h and an estimated
3.09 TB, but the four-hour run without the LFP analog is not in the dataset.
Round 1 found that the paper's absolute numbers match only at that 500 um
radius, that the assumed point was chosen partly because it reproduces the
paper, that reading (i) uses the Methods' point 200 um from the arena's edge,
that Table 5's rate column looks permuted, that load balance does not support
equal memory per process, and that the stricter theta-stability test was the
attempt's own; in reply 100 um around (2000, 500) um was shown as a variant
everywhere, a cell testing whether the LFP analog locates the electrode was
added, the OSF control's receipt was printed beside the descriptor's entry,
the memory estimate was rested on how cells are spread over processes and on
the benchmark runs, and the radius gap went to a reader in
`questions/bezaire-2016.yaml`, where it is still unanswered. Round 2 found
sentences the outputs did not support, on the Table 5 p-values, the Figure 6H
percentages and p-values, the fig6a deviation and the README, which were
corrected, and held that the LFP test was understated; it is now reported in
full with a new major finding, and the criterion of `fig4a-theta-stable` went
to a reader as a defect. The author's session took about 1 h 20 min (11:35 to
12:53 UTC), and the notebook, which streams 15.3 GB with a 2.7 GB peak, ran in
660 s at first, 587 s after the answer and 485 s at the end. Nothing failed in
the final run.

The 4 s control run of Figures 3 to 5 and Tables 5 and 7, listed in the data
descriptor as ca1_nlfp_long_exc_065_01_02, is not in sim-1 (live, old or tmp)
(major); the OSF run used in its place has another name and a RunTime of
45107.5 s against the descriptor's 55377 s. Other runs the paper reports are
deposited neither in sim-1 nor on OSF (major): the Figure 6C run with the
pyramidal-to-pyramidal connections removed, the first control of Figure 6H, the
runs with scaled-up inhibition and the all-PV+ runs with resting-potential SD 5
and 2 mV, though the descriptor says it holds all simulations of the paper.
Three runs end before the duration their receipts record (major):
ca1_50alldis_PV and ca1_50alldis_SOM record 4000 ms, and the descriptor 1600
ms, but end at 2900 ms, and ca1_centerctrl_halfPC records 2000 ms and ends at
1900 ms. The receipts' ElectrodePoint may not be where the LFP analog was
computed (major): in the three runs that record 2000;500;120 the LFP's 25 to 80
Hz band correlates with the pyramidal cells within 500 um of the edge points
200;100 and 200;500 (|r| 0.79 to 0.94) far more than with those around the
recorded point (0.09 to 0.61), while in the runs that record no point 2000;500
gives the highest correlation in 24 of 29, and the files cannot settle which
reading holds. Most 2000 ms runs record no ElectrodePoint, and the paper's
legends say 100 um around the Methods' point while SimTracker takes each run's
MaxEDist and ElectrodePoint. The receipts of ca1_centerctrl_2xPC and
ca1_centerctrl_halfPC hold a shell error message as their UID, the 2xPC receipt
names the run ca1_centerctrl_2xPC_00, and neither run has an lfp.dat.
memory.dat records host 0 only, and every reading is 0 in the Comet runs of
Figure 6D. The descriptor gives the convergence steps in the opposite order to
the connection counts and the paper. The bucket's old/ and tmp/ hold copies of
ca1oVgH_OLM_01 and ca1oVgH_bench_09 that differ from the live/ files, with
nothing saying which is current. In the paper, Table 5's firing-rate column is
permuted across cell types, each value within 0.05 Hz of another type's rate
while the phases match by type, and the text's 5.19 billion synapses is 5.14e9
in Table 1 and the runs. Four questions are put to the paper's authors: which
radius and point the tables used for each run, which signal, cells and window
give the 71 Hz gamma, which spectrogram parameters and stability test Figure 4A
used, and where the electrode was in the runs that record none.

The author's points on the protocol: crcns.md describes zip archives read in
place with fsspec, but sim-1 holds tar.gz archives, which were streamed with
one GET each, and range requests hit HTTP 429 on OSF; it is unclear whether a
paper deposit the registry does not list belongs under `datasets` or `inputs`,
and it was put under `inputs`; the question route covers only a claims file
that misreads the paper, not one that omits the code's variant; `measured`
cannot mark an expected value that cannot be tested, such as a missing run;
"record the first reading" does not say what to record when no reading
matches, and the first listed was recorded; the clock check is written for
trial tables, and an LFP shift test was used for the simulations; and seeds did
not apply, as no analysis uses random draws.
