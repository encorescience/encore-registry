# Decramer et al. (2019) from DRYAD:qd4vd71

Tests the findings of [Decramer et al. (2019)](https://doi.org/10.1371/journal.pbio.3000280) on
[DRYAD:qd4vd71](https://doi.org/10.5061/dryad.qd4vd71) (version id 38603), recordings from two patients with Utah arrays in
the lateral occipital complex. The deposit holds the values behind the figures, not trials or single units, so 14 of the
paper's 41 claims can be tested.

| Claim | Outcome |
|---|---|
| Multi-unit activity becomes selective at 125 ms | Reproduced, on an assumption |
| The LFP shows a broad-band power increase in all four conditions | Reproduced; not established below 30 Hz |
| Average high-gamma power is higher for intact than for scrambled images | Reproduced |
| Single-unit responses rise with stimulus rank, scrambled controls do not (Table 2) | Reproduced |
| Single-unit half-maximum at rank 17 (shapes) and 16 (lines) | Reproduced |
| No single-unit tuning for scrambled controls | Reproduced, on an assumption |
| The same rank tuning in multi-unit activity | Reproduced |
| The same rank tuning in high gamma | Reproduced |
| Best shape 3 to 4 times the worst in high gamma, half-maximum at rank 15 | Partially reproduced |
| No high-gamma tuning for scrambled controls | Not reproduced, on an assumption |
| Neighboring electrodes share little of the shape preference | Reproduced |
| Receptive fields of 473 square degrees on average | Not reproduced |
| The average receptive field includes the fovea and the ipsilateral hemifield (single units, patient 1) or both hemifields (high gamma) | Reproduced, on an assumption |
| 3D preference is kept at every position in depth | Partially reproduced |
| Position of the arrays in the fMRI activations (two claims) | Blocked: metadata insufficient |
| Counts, latencies and tests over units, channels or trials, example units, behavior (25 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The ranking claims start from the deposited means over channels. They show that Table 2 follows from those curves, not that the
curves follow from the recordings.

The average single-unit receptive field has no contralateral position above half of its maximum, and its foveal position is at 0.08 of
it; a midline position next to the fovea and two ipsilateral ones are above half. The high-gamma maps are above half everywhere, which
the normalization makes almost certain.

Checks that were made: the shape of every array, the time of stimulus onset from the
normalization of the LFP, duplicate channels (none), the Figure 2 workbook against the `.mat` files, and all 28 rows of Table 2
against regressions on the deposited means. The notebook prints the files' MD5 digests; the verifier compared them with Dryad's list,
and they match. The baseline-normalized LFP power was also compared with simulated noise that holds no
response, because the normalization raises the average above 1 by itself.

The attempt record, with the reasons, the differences from the paper's method and the problems found in the data, is
[`attempts/decramer-2019-01.yaml`](../../attempts/decramer-2019-01.yaml).

- `reproduce_decramer_2019.ipynb`: the analysis. It takes about three minutes.
- `loc_arrays.py`: reading the files, and the measures. Other notebooks on this dataset can import it.
