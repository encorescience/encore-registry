# Kaku, Liu et al. (2025) on dandiset 001619

Tests the findings of "A brainstem map of orofacial rhythms" (bioRxiv,
doi:10.1101/2025.01.27.635041) on DANDI:001619, version 0.251027.1953, from the claims in
`claims/kaku-2025.yaml`.

- `reproduce_kaku_2025.ipynb`: the data check, one section per tested claim, and a summary.
  It streams all 335 NWB files once, with 4 processes; in the runs made so far the pass took 30
  to 47 minutes and the whole notebook 42 to 62 minutes, with the download speed. Two runs of the same code gave slightly different numbers (for example 70 or
  71 sessions in fig1g); the cause was not established, and every outcome is the same under both.
- `kaku.py`: reading the files, and ports of the paper's analysis code
  (github.com/NuoLiLabBCM/KakuEtAl2025 at commit fbc0abe, MIT licence): onsets of licks,
  inspirations and swallows, the lick-breath timing measures, phase tuning, swallow
  modulation, and cross-correlograms. It also reads the Allen CCF 2017 annotation volume
  (25 um, checked by MD5) for the extents of AMB, IRN and NTS.

Checks made on the data (notebook, cells tagged `sanity`): file, session, subject and unit
counts; the unit-quality filter; the CCF ranges and region names against the Allen 2017
structure tree; the airflow sampling interval and its trial-relative clock; that the two probe
files of a session hold the same airflow and tracking; that no airflow trace repeats across
sessions; that spikes and video share the trial clock (licking-phase modulation with the
true and with a shifted trial pairing); that airflow and video belong to the same trials
(lick-locked airflow with the true and a shifted pairing, and its latency across sessions);
and that the files' CCF positions match the Allen CCF 2017 annotation volume (the region the
files give is the structure at the unit's position for 96% of units).

Problems found in the data: the spike index of the Units table holds start offsets, so a
standard NWB reader gives every unit the previous unit's spikes; 19 files have CCF columns
longer than their unit tables; the trials tables give 0 as every start and stop time; the
files hold no trial types, cues, lick directions or stimulation markers; and in 8 mice the
tongue detection switches on and off within single protrusions.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.
