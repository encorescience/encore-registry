# Neto et al. (2018) from CRCNS evi-1

Tests the findings of [Neto et al. (2018)](https://doi.org/10.3389/fnins.2018.00715), "Does
Impedance Matter When Recording Spikes With Polytrodes?", on CRCNS
[evi-1](https://doi.org/10.6080/K07M064M). The data set holds 32-channel polytrode recordings in
which 16 electrodes are PEDOT-coated and 16 left uncoated in a chess board pattern: one recording
with the headstage inputs shorted, three in saline (one per probe) and eleven in rat cortex and CA1
under ketamine or urethane. It holds no impedance measurements and no spike sorting.

| Claim | Outcome |
|---|---|
| Gold coating lowers impedance, which rises again after surgery (Fig. 1D) | Blocked: data missing |
| PEDOT coating impedance stays stable over repeated surgeries (Fig. 1E) | Blocked: data missing |
| Impedance 1.1 MOhm pristine, 0.084 MOhm PEDOT (Fig. 2B) | Blocked: data missing |
| Saline noise 5.7 uV pristine, 3.9 uV PEDOT, about 30% lower (Fig. 2C) | Reproduced |
| In saline sigma_RMS and sigma_Median are similar | Reproduced |
| Thermal noise from the impedance spectra (Fig. 2D) | Blocked: data missing |
| Electronic noise with shorted inputs 2.0 uV | Reproduced |
| Urethane cortex noise 8.4 uV pristine, 5.8 uV PEDOT, 30% lower (Fig. 2H) | Reproduced |
| Ketamine cortex noise 15.4 uV pristine, 14.8 uV PEDOT (Fig. 2H) | Reproduced |
| Noise is higher under ketamine than under urethane | Reproduced |
| In vivo sigma_RMS exceeds sigma_Median | Reproduced |
| 103 well-isolated neurons from Kilosort and Phy | Blocked: too large |
| Largest spike equally likely on coated and uncoated electrodes (Fig. 2I) | Blocked: too large |
| Spike amplitudes similar on coated and uncoated electrodes (Fig. 2I, S6) | Blocked: too large |
| Voltage-divider signal loss of 7%, 1% and 20% | Reproduced |

The spike claims need the authors' curated spike sorting, which is not deposited; sorting the
eleven recordings again with Kilosort4 on the runner's CPUs, timed in the notebook on two blocks of
one recording, would take more than twice the one hour time limit. The record, with the reasons and the differences from the paper's method, is
[`attempts/neto-2018-01.yaml`](../../attempts/neto-2018-01.yaml).

Checks made on the data: the MD5 of every file read against the data set's checksums, DataSummary
against Supplementary Table S1, the coating pattern against the paper's code and against the noise
of each channel in saline, the recording parameters of every ReadMe against the values (offset,
type, rail values, durations), the sampling rates of the saline and shorted recordings against the
amplifier's band edge (it confirms the saline rates; the shorted recording shows no edge), and
recordings or channels deposited twice.

- `reproduce_neto_2018.ipynb`: the analysis. It takes 10 to 20 minutes, most of it streaming and
  filtering the recordings, whose speed varies between runs, and about 2 minutes timing Kilosort4.
- `evi1.py`: streaming the recordings from the CRCNS bucket, the noise measures and the Kilosort4
  timing. Other
  notebooks on this data set can import it.
