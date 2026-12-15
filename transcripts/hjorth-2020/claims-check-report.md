I checked `claims/hjorth-2020.yaml` and it is ready for an attempt. I added a `checks` entry with `ready: true`. Nothing was committed.

**Checker:** `claims/hjorth-2020.yaml: 24 claims, 24 quotes, 0 statistical values, 0 problems` (the original file gave 22 claims and 0 problems).

**Changes, by claim**
- **fig9a-cortical-depressing-thalamic-facilitating:** the statement said all three cortical inputs depress. The paper only says "several sources ... including the contralateral M1", so I narrowed the statement to that.
- **fig9a and fig9b-dspn-dspn-facilitating:** reading (a), second over first PSP, is now tied to the paired pulse ratio (PPR) the SI defines. Reading (b), eighth over first, is marked as a measure the paper doesn't name. The paper's other ratio, RTR (last to first), is noted as measuring the recovery pulse.
- **fig8a-connection-probabilities-match:** the statement had added "within their Wilson score intervals", which belongs in the criterion, and the old quote never said the model matches. I replaced the quote with the sentence saying synapses are pruned to match the observed probabilities. I fixed the paragraph numbers in the source and added the pair totals the text gives (n = 105 and n = 294). I also added the main text's FS-LTS figure of 14%. The criterion now notes that the figure legends draw the Wilson comparison and that 95% is a standard choice, not the paper's.
- **fig2e-bap-calcium-falloff:** the statement says the models behave "as in experiments", but the criterion only tested the models. The Day et al. data points are now fitted and judged the same way. Both thresholds are marked as this file's choices.
- **fig5ce-chin-rebound-pause:** the criterion required spontaneous firing with no injected current. The SI says "with minimal stimulation", so two readings of the holding current are now named.
- **fig4c-lts-subthreshold-variability:** the criterion required exactly nine series. It now requires at least nine. The overlap rule is marked as this file's reading.
- **fig5b-chin-ih-sag:** the statement called the sag "Ih-mediated", which recordings alone can't show. It now follows the paper's wording: a prominent Ih current, seen as a sag. The thresholds are marked as this file's choices.
- **fig10-network-6-46-million-synapses:** I removed the unsupported assertion that the random seed can't move the synapse count past the tolerance. Counts from three seeds are now reported, the cell density is added, and the shape of the simulated volume is named as open.
- **New claims:** `fig8d-spn-spn-distal-synapses` (the model needed fewer proximal SPN-SPN synapses to match the experiments) and `figs4d-fs-spn-matched-untuned` (the FS to SPN response matched Straub et al. without tuning). Both are findings the paper reports that had no claim.

**Still open**
- Most criteria use thresholds the paper never gives, for words like "close", "high", "prominent", "similar" and "matched". Each criterion names them as this file's reading, so outcomes on those claims rest on assumptions.
- I did not check the details taken from the Snudda code against the repository: cell identifiers, model folders, the PSP amplitude method and the input file names.
- The paper doesn't say which of the M1LH and M1RH files is ipsilateral.
- The SI describes a replication of Chuhma et al. (10% of SPNs activated) but states no result apart from its use in tuning, so I added no claim for it.
