# Guy, Knopp, Chase, Holder-Pearson & Chase (2023) from PhysioNet pressure-flow-circum-cpap

Tests the findings of [Guy et al. (2023)](https://doi.org/10.3390/s23249774) on
[PhysioNet pressure-flow-circum-cpap 1.0.0](https://physionet.org/content/pressure-flow-circum-cpap/1.0.0/)
(doi:10.13026/25q9-y416). The dataset holds airway pressure, flow, and chest and abdominal
circumference from rotary encoder tape measures, for 30 adults breathing normally, deeply and
panting at 0, 4 and 8 cmH2O PEEP.

| Claim | Outcome |
|---|---|
| The dataset's subjects are those of Table 1 | Reproduced |
| Single tapes correlate less with tidal volume than the scaled sum (Figure 1) | Reproduced |
| Scaled sum against tidal volume per kg, R2 = 0.79 (Figure 3) | Reproduced (0.796) |
| Scaled sum against tidal volume, R2 = 0.72 (Figure 2) | Reproduced (0.726) |
| Unscaled sum, R2 = 0.75 per kg and 0.69 | Reproduced (0.774, 0.717) |
| Weight normalisation improves the correlation | Reproduced |
| Offset of about 1 mL/kg | Reproduced under one of two readings (1.03; the other gives 1.72) |
| Fits within subjects are tighter than the pooled fit (Figure 5) | Reproduced |
| Women less variable than men (Figure 4a) | Reproduced |
| The two asthmatics have their own, differing trends (Figure 4b) | Reproduced |
| Vapers show lower scaled expansion for a given tidal volume (Figure 4c) | Reproduced |
| The abdominal to thoracic pattern is consistent within a subject (Figures 6 to 8) | Reproduced |
| Some subjects pant with the abdomen dominant, others with the chest (Figure 8) | Reproduced |
| Subject 3: deep breaths largest, panting smallest (Figures 9 to 11) | Reproduced |
| Subject 3: the chest lags the abdomen in panting (Figures 9 to 11) | Reproduced |
| Subject 3: loops widest in panting, then deep, then normal (Figure 12) | Reproduced at 4 and 8 cmH2O, resting on an assumption about which PEEP the figure shows |
| Normal breathing: abdominal to chest ratio falls with PEEP (Figure 13) | Reproduced |
| Deep breathing has more chest contribution than normal (Figure 14) | Reproduced |
| Deep breathing: spread of the ratio grows with PEEP (Figure 14) | Reproduced |
| Panting has the highest median abdominal contribution (Figure 15) | Reproduced |
| Normal breathing: abdominal motion exceeds chest motion | Reproduced (at 0 cmH2O) |

The paper links no code and leaves open how breaths, tidal volume, peak expansion and R2 were
computed. The notebook runs every reading the claims file names; the outcomes hold under all of
them unless the notebook says otherwise. The attempt record, with the reasons and the differences
from the paper's method, is [`attempts/guy-2023-01.yaml`](../../attempts/guy-2023-01.yaml).

Checks of the data against its description, shown in the notebook's `sanity` cells: the files
listed and their SHA-256 against the version's `SHA256SUMS.txt`; the count of subjects, PEEP
levels and breath types; the 100 Hz time step; the columns, units and ranges of pressure, flow,
tidal volume and circumferences; the median pressure at each PEEP setting; the format of the
breath start indices; tidal volume against the integral of flow; the shared clock of flow and
tapes, by the breath-wise relation of tidal volume with tape expansion with the tape breaths
shifted (within trials, R2 0.556 unshifted, 0.052 or less shifted) and by the lag of flow against
the rate of change of circumference; recordings deposited twice (none); and the start of each processed file, which is consistent
with a start at inspiration (flow rises above 0.05 L/s within the first 0.5 s in 268 of 269
trials; leaving out each trial's first breath changes no outcome of the pooled R2 claims, the only
ones it was run for). The cells tagged
`finding-...` show the problems found: the paper's subject numbering differs from the dataset's
after the excluded subject; expired volume is under 20% of the inspired volume in 26 of 269 trials, and in 12 of them the inspiratory volumes are
inflated as well; all 269 raw unit files end
with about 1.5 s of rows of negative time; `subject-info.csv` is an Excel workbook; the README's file and column
names differ from the files'; some trials are longer or shorter than described; and the type of
use is missing for three smokers or vapers.

- `reproduce_guy_2023.ipynb`: the analysis. It takes about two minutes, most of it streaming the
  files.
- `cpapbreath.py`: loading with checksum checks, breath delimitation, breath-wise volume and
  expansion, mean breaths and loop areas. Other notebooks on this dataset can import it.
