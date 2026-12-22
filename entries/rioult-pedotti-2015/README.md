# Rioult-Pedotti et al. (2015) from Dryad mp5s3

Tests the findings of [Rioult-Pedotti et al. (2015)](https://doi.org/10.1371/journal.pone.0124986) on
[DRYAD:mp5s3](https://doi.org/10.5061/dryad.mp5s3) (version id 2823), which holds reaching success and latency per rat and
session and field potential amplitudes per slice recording.

Of 26 claims, 21 are reproduced and 5 are blocked because their data are not in the files. The statistics the paper prints for
the behaviour experiments are recovered almost exactly. One outcome, LTP with the PLC agonist alone, rests on an assumed
baseline.

| Blocked claim | What is missing |
|---|---|
| fig2b-latency-no-group-difference | latencies of the cannula experiment |
| text-pka-inhibitor-baseline-transmission-unchanged | amplitudes with the PKA inhibitor |
| fig5a-d2-antagonist-reduces-ltp | slices with raclopride alone |
| fig5a-plc-agonist-rescues-ltp-d1 | slices with SCH23390 and the PLC agonist |
| fig5b-baseline-transmission-unchanged | two of its five conditions |

A reproduced claim here means that the deposited values give the paper's result. Three problems in the files bear on what they
show. Eight of the 12 Fig 2A controls have the same success rates as rats of Fig 4B, five of them from the PLC agonist group.
The first session is entered twice in the Fig 2A and Fig 3A files. Two slice recordings are in both the PLC inhibitor and the
raclopride + agonist workbooks. The notebook shows each, and the Fig 2A results without the shared rats and without the
repeated session.

Checks made and passed: file digests against Dryad's list, group sizes against the paper, ranges of success rates and
amplitudes, and the deposited value per recording against the responses it averages.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/rioult-pedotti-2015-01.yaml`](../../attempts/rioult-pedotti-2015-01.yaml).

- `reproduce_rioult_pedotti_2015.ipynb`: the analysis. It takes under a minute.
- `m1plc.py`: reading the Prism and Excel files, the repeated measures ANOVA, Dunnett's tests and the LTP measures.
