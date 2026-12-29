# Mughrabi, Gerber et al. (2023) from SPARC dataset 418

Tests the findings of [Mughrabi, Gerber et al. (2023)](https://doi.org/10.1186/s12974-023-02902-x) on
[SPARC:418](https://doi.org/10.26275/cokc-3yfs), version 1, which holds 80 fast-scan cyclic
voltammetry recordings from the spleens of 30 mice.

| Claim | Outcome |
|---|---|
| Oxidation potential of NE in the spleen is 0.88 V | Not reproduced |
| NE gives a transient and saline does not (authors' repository) | Reproduced |
| Oxidation current rises with the NE dose | Reproduced |
| Qo is linear in NE (r = 0.79) | Reproduced |
| Detection threshold of 0.1 ug/mL or less | Reproduced |
| Splenic nerve stimulation gives a transient and sham does not | Not reproduced |
| Latency of seconds, duration of seconds to minutes | Reproduced |
| Magnitude and duration rise with splenic intensity | Not reproduced |
| Qo rises with splenic intensity | Not reproduced |
| Reserpine abolishes the signal | Reproduced |
| Lidocaine reduces the signal | Partially reproduced |
| Qo rises with vagus nerve intensity | Reproduced |
| Efferent, not afferent, optogenetic stimulation gives the signal | Partially reproduced |
| Splanchnic nerve stimulation gives the signal | Reproduced |
| Voltammograms have consistent shapes | Reproduced |
| Oxidation potential is similar across conditions | Not reproduced |
| Ranges of peak current and Qo | Not reproduced |
| Vagus nerve stimulation gives less than splenic | Partially reproduced |
| In vitro potentials, vagus nerve sham, vagotomy (2), 30 against 2 Hz, heart rate, TNF (4) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has fewer animals than the paper for most claims. The two claims on the oxidation
potential and the one on ranges are not reproduced on these animals, while the authors' own table
of results, with all animals, gives the paper's 0.88 V and no difference between conditions. The
three claims on splenic nerve stimulation that are not reproduced hold in one of two animals. In the
other, the largest signals had not returned to baseline when the 180 s segment ended, and the
published algorithm scores them as zero. Over one fixed window, which is not in the paper, both animals
have a charge above sham, and a charge and peak current that rise with intensity. The dataset's readme says that subjects that
did not respond were left out, which favours every claim that a stimulus elicits a signal. The claim on Qo and vagus nerve
intensity rests on the start of the trains, and would not be reproduced with a later start. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mughrabi-2023-01.yaml`](../../attempts/mughrabi-2023-01.yaml).

Checks made on the data: the voltage of each sample is the same in all recordings and is the sweep of
the paper; every file read has the checksum the manifest gives; eight recordings are also in the authors'
table of results, and the port of their algorithm rebuilds the stored current traces to 0.002 nA; the
stimulus artefacts of the splenic recordings fit the timing in that table. Those of the vagus and
splanchnic recordings do not show the timing. The table has one recording of each of the two electrical vagus nerve animals,
and that timing is assumed for their other recordings; the rise of the signal fits it. The table has none of the
dataset's optogenetic or splanchnic recordings, so their timing is an assumption, taken from other recordings of the same nerve.

- `reproduce_mughrabi_2023.ipynb`: the analysis. It takes a few minutes, most of it streaming the files.
- `spleen_fscv.py`: loading the recordings, the authors' algorithm for the oxidation charge Qo, and
  its variants. Other notebooks on this dataset can import it.
