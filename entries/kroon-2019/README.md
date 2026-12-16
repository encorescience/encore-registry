# Kroon, Dawitz, Kramvis et al. (2019) on EBRAINS dataset H38T-5C2

Tests the findings of [Kroon et al. (2019)](https://doi.org/10.3389/fncel.2019.00315) on
[EBRAINS H38T-5C2](https://doi.org/10.25493/H38T-5C2), version v1, which holds one current-clamp
step recording for each of 15 layer 1 and 14 layer 2/3 interneurons from human temporal cortex.
The paper's DHPG recordings, pyramidal neuron recordings and immunohistochemistry are not in it.
The GRM1 and GRM5 expression claims use the Allen Institute human MTG single-nucleus RNA-seq release
of 2018-06-14 (Hodge et al., 2018), which the paper cites.

| Claim | Outcome |
|---|---|
| SST interneurons strongly express GRM1 and GRM5 (Allen data) | Partially reproduced (assumed CPM) |
| L1 interneurons express GRM5 but rarely GRM1 (Allen data) | Not reproduced (assumed CPM) |
| PV interneurons express GRM5 more than GRM1 (Allen data) | Reproduced |
| Most L2/3 pyramidal neurons express GRM1 and GRM5 (Allen data) | Reproduced (assumed CPM) |
| The 23 claims on DHPG recordings, pyramidal neurons and immunohistochemistry | Blocked: data missing |

The paper does not say which read counts its CPM uses. The outcomes marked "assumed CPM" use exon
plus intron counts, the release's own CPM measure; with exon-only counts they become not reproduced,
reproduced and partially reproduced, in that order. The PV claim holds under both.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/kroon-2019-01.yaml`](../../attempts/kroon-2019-01.yaml).

Checks made on the dataset (in the notebook's data check): the file list against the overview
spreadsheet; patients and sexes against the data descriptor; units and ranges of the membrane
potential; sampling rates, sweeps and step amplitudes from each file's protocol, and the step
command against the recorded command current where it is recorded; holding currents against the
overview; dates in file names, the overview and the files; recordings deposited twice (none);
the overview's patients against the paper's Table 1; and a description of the cells' firing.
For the Allen release: its sha256, the count of nuclei and layers, and the genes detected per
nucleus against the release's own count, and the cluster each inhibitory nucleus is pooled by.

- `reproduce_kroon_2019.ipynb`: the analysis. It takes about four minutes, most of it streaming the
  Allen count matrices.
- `kroon2019.py`: reading the ABF files from the EBRAINS data proxy into memory, step protocols and
  cell features, and streaming the Allen matrices for GRM1, GRM5 and library sizes, with exon plus
  intron and exon-only counts.
