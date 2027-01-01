# Kim et al. (2022) from DANDI:000489, 000448, 000548, 000549 and 000550

Tests the findings of [Kim et al. (2022)](https://doi.org/10.1016/j.bioelechem.2022.108319) on bipolar cancellation of electroporation, on the five datasets published with the paper: [000489](https://dandiarchive.org/dandiset/000489/0.230518.1811) (Fig. 2), [000548](https://dandiarchive.org/dandiset/000548/0.230519.1825) (Fig. 3), [000549](https://dandiarchive.org/dandiset/000549/0.230519.2043) (Figs. 4 and 5), [000550](https://dandiarchive.org/dandiset/000550/0.230520.1609) (Fig. 6) and [000448](https://dandiarchive.org/dandiset/000448/0.230421.1844) (Fig. 7).

| Claim | Outcome |
|---|---|
| For unipolar 600 ns pulses and for bipolar 600+600 ns pulses with every second phase amplitude, a train of 5 pulses at 1 Hz evoked YP uptake that increased with the local electric field strength. | Partially reproduced |
| The vertical scale of the Fig. 2A panels goes from 1200 a.u. for unipolar pulses down to only 250 a.u. for bipolar pulses with a 75% second phase. | Not reproduced |
| YP uptake increased exponentially with the field strength, and the second phase did not change the slope of the exponential fits on a semi-log scale. | Not reproduced |
| The strongest inhibition of YP uptake, to about 20% of the uptake after unipolar pulses, was reached with a second phase of 50 to 75% of the first (p < 0.01). | Not reproduced |
| Between 8.7 and 15.1 kV/cm the degree of inhibition by the second phase did not depend on the field strength. | Not reproduced |
| Inhibition was weaker at 6.7 kV/cm than at the higher field strengths, with p < 0.01 for the 50% bipolar pulses and p < 0.05 for the 100% bipolar pulses. | Reproduced |
| Uptake rose with field strength and with pulse number for both uni- and bipolar pulses, almost linearly with the number of pulses, so that plots for 5, 10 and 15 pulses look alike when the y-axis is scaled to 800, 1600 and 2400 a.u. | Not reproduced |
| The relative efficiency of 50% bipolar pulses was the same for 5, 10 and 15 pulses and did not depend on the field strength. | Not reproduced |
| Bipolar 300+300 and 600+600 ns pulses with a 50% second phase gave 20 to 25% of the uptake of the respective unipolar pulses, independent of the field strength. | Not reproduced |
| Bipolar 1200+1200 ns pulses cancelled more at moderate field strengths, reducing YP uptake tenfold. | Not reproduced |
| A 50% second phase also reduced uptake by 50, 100 and 500 us pulses, to 30 to 50% of the unipolar effect, a weak but highly significant cancellation (p < 0.01). | Not reproduced |
| For microsecond pulses, cancellation was stronger at lower field strengths. | Partially reproduced |
| Along the line from anode to cathode, YP uptake was nearly symmetrical for 300 and 600 ns pulses. | Not reproduced |
| For 50 to 500 us pulses, YP uptake was significantly stronger on the anodic side (p < 0.01), and for 1200 ns unipolar pulses marginally stronger there. | Not reproduced |
| Unipolar 600 ns pulse trains at 10 to 500 kHz were as efficient as at 1 Hz, while at 833 kHz uptake was 2 to 3 times higher across the field range. | Not reproduced |
| Bipolar 600+600 ns pulse trains at all kHz rates were less efficient than at 1 Hz, barely above background, the difference being largest (2.5 times) at the highest field. | Partially reproduced |
| At 833 kHz and 12 to 15 kV/cm, bipolar pulses had only 3 to 4% of the effect of unipolar pulses, about a 30-fold reduction, the strongest cancellation in the study. | Not reproduced |
| For high-frequency bursts of nsEP, a stronger electric field enhanced bipolar cancellation. | Reproduced |
| Unipolar 600 ns pulses depolarized the membrane quickly at the cathode-facing pole of the cell and hyperpolarized it in mirror image at the anode-facing pole. | Reproduced |
| Fitting the cathodic pole response to the first unipolar pulse gave a charging time constant of 200 ns and a maximum polarization of 31% emission change (425 points, r = 0.93, p < 0.0001), and the discharge after it a time constant of 520 ns from 31.5% (425 points, r = 0.85, p < 0.0001). | Not reproduced |
| Fits to the later pulses of the unipolar train gave the same kind of difference between charging and discharging time constants as the first pulse. | Partially reproduced |
| Bipolar pulses caused the same initial polarization as unipolar ones during the first phase, followed by a faster discharge and an overshoot into the opposite polarity. | Reproduced |
| In 833 kHz trains, bipolar pulses caused the membrane potential to alternate repeatedly between positive and negative values. | Reproduced |
| With 600 ns unipolar pulses at 833 kHz, each pulse charged the membrane to the same peak, with no stepwise build-up; the pulses merged into a continuous sawtooth polarization. | Reproduced |
| In the worst case tested, trains of 5 bipolar pulses (second phase 50%) at 1 Hz heated the sample to no more than 30 degrees C; at 833 kHz heating exceeded 30 degrees C but never reached 44 degrees C, and stayed close to 30 degrees C along the bb' line. | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: the two channels of each image against each other, repeated images, the electrode spacing against the assumed pixel size, the computed field against the paper's value, each monolayer file's description against its name, dishes per condition, and the pulse timing in the strobe recordings. The attempt record, with the reasons, the differences from the paper's method and the problems found in the data, is [`attempts/kim-2022-03.yaml`](../../attempts/kim-2022-03.yaml).

- `reproduce_kim_2022.ipynb`: the analysis. Most of its time is streaming the images.
- `earlier_findings.ipynb`: checks of four findings of the earlier attempt, kim-2022-02, for the comparison of the two attempts in the record.
- `pulses.py`: streaming, field model, monolayer and strobe measures, fits and tests. Other notebooks on these datasets can import it.
