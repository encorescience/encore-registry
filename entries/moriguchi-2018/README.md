# Moriguchi et al. (2018) from PhysioNet plantar 1.0.0

Tests the findings of [Moriguchi et al. (2018)](https://doi.org/10.1371/journal.pone.0195309) on
[PhysioNet plantar 1.0.0](https://physionet.org/content/plantar/1.0.0/), which holds per-contact
plantar pressure tables (rear foot, midfoot, forefoot, total surface) for 20 healthy men who walked
10 m four times before and four times after electrical stimulation of the tibialis anterior, raw
EMG of the tibialis anterior and gastrocnemius medialis for 9 of them, and a summary sheet with the
gait parameters and ankle range of motion.

| Claim | Outcome |
|---|---|
| Peak pressure falls under the forefoot, rear foot and total surface (three claims) | Reproduced |
| Pressure time integral falls under the forefoot, rear foot and total surface (three claims) | Reproduced |
| Midfoot PP and PTI do not change | Reproduced |
| Ankle dorsiflexion range of motion does not change | Reproduced |
| Walking speed, steps, stride length, stance and swing time do not change | Reproduced (assumes the authors' Summary sheet decides; stance time from the pressure files shortens with the cleaned data) |
| HS-FF lengthens and FF shortens | Reproduced |
| Forefoot contact duration falls | Reproduced |
| Rear foot contact duration falls | Reproduced (assumes the duplicated 007 and 009 recording is counted once; not significant as deposited) |
| EMG activation sequence and Table 3 (five claims) | Blocked: data missing |

The pressure files hold one foot and several contacts per walk; which contacts the paper used is
not stated, so the notebook runs one middle contact and all contacts but the first and last. The
EMG claims need the heel strike signal, which is not deposited, and the data are consistent with
the EMG and pressure files not sharing a time zero. The data have problems: subject 007's post-ES walks are the same files as
subject 009's pre-ES walks, three more pairs of walks share most of their tables, one walk of
subject 005 and one of subject 006 share their forefoot table, and in ten walks the total-surface
table disagrees with the area tables. The main analysis drops these 21 walks
(17 subjects remain), and shows beside it the data with only the 007 and 009 copies dropped (18
subjects) and the data as deposited.

Checks made on the data: every file against SHA256SUMS.txt; the contact times on the 50 Hz grid
and End minus Start against the contact duration; the EMG sampling interval; the stride period of
each EMG walk against its pressure walk; the shared clock of EMG and pressure (the phase of the
GM within the stride is spread evenly over the walks, which a shared clock would not give); the
Summary sheet's counts and ranges, and Summary-sheet.xlsx against Summary-sheet.txt (the same
values); stance and swing time from the pressure files against the Summary sheet; and internal
consistency and duplication of the pressure tables.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/moriguchi-2018-01.yaml`](../../attempts/moriguchi-2018-01.yaml).

- `reproduce_moriguchi_2018.ipynb`: the analysis, about two minutes, most of it reading the files.
- `plantar.py`: reading and checking the files, the gait events and the per-walk and per-subject
  measures. Other notebooks on this dataset can import it.
