# Jankowski et al. (2014) from DRYAD:j68v0

Tests the findings of [Jankowski et al. (2014)](https://doi.org/10.7554/eLife.03075) on
[DRYAD:j68v0](https://doi.org/10.5061/dryad.j68v0), version 577. The deposit holds reports of plots for 483 units
of nucleus reuniens in three rats, and no spike times or tracker data. The numbers are read back from the
vector drawings.

| Claim | Outcome | Measured |
|---|---|---|
| NRe holds cells that signal head direction (`fig1a-hd-cells`) | Reproduced, on an assumption | 16 of 16 panels with an outline above 2, lowest 2.55 |
| Peak directional rates of the 18 cells of Figure 1A (`fig1a-peak-rates`) | Reproduced, on an assumption | 17 of 17 identified cells within tolerance with 5 bin smoothing |
| 42 of 483 NRe cells are HD cells (`hd-cell-prevalence`) | Reproduced, on an assumption | labels 42 of 483; by rule 39 of 483 (8.07%) |
| 19 of 483 NRe cells skip theta cycles (`theta-skipping-prevalence`) | Reproduced, on an assumption | labels 19 of 483; by published rule 25 of 483 |
| Counts of the other classes (`other-cell-classes`) | Reproduced, on an assumption | labels 55, 23, 21, 14, 309; 57 below 1 Hz (3 of 8 readings agree) |
| 758 units in 3 rats (`units-recorded`) | Blocked | metadata insufficient |
| Electrode track and cells lie in NRe (`fig1c-recording-sites`) | Blocked | data missing |
| Turning the lights off changes nothing (10 cells) (`fig1-light-dark`) | Not reproduced, on an assumption | peak direction turns back by 13.5 degrees from dark to light 2 (corrected p 0.001 for 5 tests, 0.004 for 15); smallest corrected p 0.129 with angles as they stand |
| Arena shape changes nothing (10 cells) (`fig2-arena-shape`) | Reproduced, on an assumption | smallest corrected p 0.25 |
| Peak rates of two cells in four sessions (`fig2ad-example-peak-rates`) | Partially reproduced, on an assumption | 6 of 8 within tolerance |
| 22, 15 and 3 cells followed over days (`stable-across-days-counts`) | Partially reproduced | 23, 16 and 2 |
| Preferred direction is stable across days (`no-remapping-across-days`) | Partially reproduced, on an assumption | 19 of 22 cells stay within 22.5 degrees |
| One cell is the same from day 1 to 16 (`fig1d-sixteen-day-cell`) | Partially reproduced, on an assumption | directions within 18.6 degrees; spike size outside day 1's SD on some days |
| Directional firing from the first minute (`fig2cf-first-minute`) | Reproduced, on an assumption | both cells, by movement direction |
| About half the HD cells have a separation angle (`cw-ccw-separation-half`) | Not reproduced, on an assumption | 39 of 42 (93%) at a bound of 5 degrees |
| Mean direction is the same for both turning directions (`cw-ccw-mean-direction`) | Not reproduced, on an assumption | 10.9 degrees, p = 0.0018; p = 0.18 with angles as they stand |
| No HD cell is modulated by place (`fig2be-no-spatial-modulation`) | Not reproduced, on an assumption | 8 of 42 (whole map), 21 of 42 (preferred sector) fail an assumed bound, and so do about 4 and 21 simulated directional cells |
| NRe holds theta skipping cells (`fig3-theta-skipping-cells`) | Reproduced | index above 0 in 19 of 19 |
| Theta skipping index 0.334, jump factor 0.367 (`theta-skipping-index`) | Reproduced | 0.334 and 0.368 |
| Frequencies 8.670 and 4.334 Hz, ratio 2.00 (`theta-skipping-frequencies`) | Reproduced | 8.542, 4.260, 2.005 (sessions pooled) |
| Theta skipping cells carry no HD signal (`fig3a-skipping-cells-no-hd`) | Reproduced, on an assumption | 0 of 19 above 2, highest 1.33 (1.62 without smoothing) |
| Theta skipping cells are found only in NRe (`skipping-cells-only-in-nre`) | Blocked | data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The two claims of no difference in direction (light and dark, clockwise and counter-clockwise) turn on how angles
are subtracted, which the paper does not say. The outcomes take the short way round the circle. With angles as they
stand, which is the t-test as written, both claims would be reproduced. With circular means that comes from a few cells
that cross 0/360 and hide the differences. With the mean directions the authors' software printed no mean
crosses; those are linear means of the angles, which do not follow the direction of a cell.

In the light and dark test only the turn back into the light is significant after correction. Mean head direction turns by
18 degrees into the dark, which is not (corrected p 0.13 for 5 tests).

Checks made on the data: the field sizes read from the drawings equal those of the authors' table, the
counts of the autocorrelograms are whole numbers, the two programs' tuning curves of a session agree within
1% of the peak, and at least 90% of the arena was explored in all but 3 of 2691 sessions. The arena is taken from the
extent of the path itself, as its walls are not in the reports, so an edge the rat never visited could go unnoticed; in 4
sessions the path is more than 5 cm narrower than usual. Dryad gives MD5 sums for its two files, and both files match.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jankowski-2014-01.yaml`](../../attempts/jankowski-2014-01.yaml).

- `reproduce_jankowski_2014.ipynb`: the analysis. It took three to six minutes in our runs, about 70% of it reading the reports.
- `nre.py`: reads the reports, bitmaps and tables, fits the autocorrelograms, and holds the shared measures.
