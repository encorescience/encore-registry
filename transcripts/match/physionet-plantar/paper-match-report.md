I wrote the verdict to `papers/match/physionet-plantar.yaml` and the file passes `python tools/paper_match.py validate`.

**doi:10.1371/journal.pone.0195309 (Moriguchi et al., 2018, PLOS ONE): `primary`, `by: agent`.** The PhysioNet plantar page cites this paper as the dataset's source study. Both describe the same study design. The archive metadata says "plantar pressure distribution and two muscles activity during gait from 20 healthy male adults", and the paper's Methods say "The subjects of this study were 20 healthy male adults".

The dataset does not hold all of the paper's muscle recordings (EMG):
- **Plantar pressure:** files (`P_001`–`P_020`) cover all 20 subjects, so the plantar pressure findings can be tested in full.
- **Muscle recordings:** files (`E_`) exist for only 9 subjects: 001, 005, 006, 014–017, 019 and 020. The paper's muscle findings, the delayed onset and peak times of the gastrocnemius, can only be tested on those 9.

I said this in the `reason` field. The paper's own data statement points to its supplementary files and does not name the PhysioNet dataset.
