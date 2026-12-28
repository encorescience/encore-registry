# Soda et al. (2019) on EBRAINS 4B2J-MWG

Establishes what can be tested of [Soda et al. (2019)](https://doi.org/10.1523/jneurosci.1985-18.2019)
on [EBRAINS 4B2J-MWG](https://doi.org/10.25493/4B2J-MWG) (v1), which holds twelve voltage-sensitive dye
recordings of cerebellar slices from four mice. No claim could be tested.

| Claims | Outcome |
|---|---|
| Table 1, Figures 1, 2 and 5 to 8: patch clamp (24 claims) | Blocked: data missing |
| Figures 3 and 4: excitation, inhibition and NMDA maps (7 claims) | Blocked: metadata insufficient |
| Figure 9: plasticity maps (7 claims) | Blocked: data missing |

The files do not say which genotype, drug or stimulation protocol each recording was made under, although
the data descriptor says the file name gives the protocol. The descriptor names one strain and no knock-out,
so drug labels alone would unblock only the WT map of Figure 3. The two folders for "slice1" and "slice2" of
Subject 03 appear to hold one slice.

Checks made: no recording is a copy of another; all twelve have the same shape and a response detected at
about the same time in the sweep (in one, S01-004, its size is within the range before the response, with or without the electrode's shadow); the descriptor's objective, pixel size, dye, slice thickness and
temperature agree with the paper's Methods.

- `reproduce_soda_2019.ipynb`: the checks, the descriptor's full text, a cell for each problem found, and an
  exploration that makes the paper's excitation/inhibition maps for pairs of recordings in both orders, with a
  positive control on invented recordings. The maps cannot supply the missing gabazine labels. It also
  searches DataCite for other datasets of the paper. It takes about two minutes.
- `vsdi.py`: streams and decodes the camera's `.dml` files and makes peak maps, balance maps and invented recordings. Its
  docstring gives the file layout, which the dataset does not document.

The attempt record is [`attempts/soda-2019-01.yaml`](../../attempts/soda-2019-01.yaml).
