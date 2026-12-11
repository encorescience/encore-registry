# Kaku, Liu et al. (2025) on dandiset 001619

Tests the findings of "A brainstem map of orofacial rhythms" (bioRxiv,
doi:10.1101/2025.01.27.635041) on DANDI:001619, version 0.251027.1953, from the claims in
`claims/kaku-2025.yaml`.

- `reproduce_kaku_2025.ipynb`: the data check, one section per tested claim, and a summary.
  It streams all 335 NWB files once (about 30 minutes with 4 processes).
- `kaku.py`: reading the files, and ports of the paper's analysis code
  (github.com/NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe, MIT licence): onsets of licks,
  inspirations and swallows, the lick-breath timing measures, phase tuning, swallow
  modulation, and cross-correlograms.

Checks made on the data (notebook, cells tagged `sanity`): file, session, subject and unit
counts; the unit-quality filter; the CCF ranges and region names against the Allen 2017
structure tree; the airflow sampling interval and its trial-relative clock; that the two probe
files of a session hold the same airflow and tracking; that no airflow trace repeats across
sessions; and that spikes and video share the trial clock (licking-phase modulation with the
true and with a shifted trial pairing).

Problems found in the data: the spike index of the Units table holds start offsets, so a
standard NWB reader gives every unit the previous unit's spikes; one file has CCF columns
longer than its unit table; the trials tables give 0 as every start and stop time; and the
files hold no trial types, cues, lick directions or stimulation markers.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.
