# Solyga & Barkat (2021) from DRYAD:41ns1rnfg

Tests the findings of [Solyga & Barkat (2021)](https://doi.org/10.7554/elife.72240) on
[DRYAD:41ns1rnfg](https://doi.org/10.5061/dryad.41ns1rnfg), version 154016: offset responses of the
anterior auditory field (AAF) and the medial geniculate body (MGB) of mice, and their part in detecting
the end of a sound.

| Claim | Outcome |
|---|---|
| A tone evokes an offset response in AAF but not in A1 | Blocked: data missing |
| Mice detect sound termination above chance | Blocked: data missing |
| Hit rate rises and reaction time falls over training | Blocked: data missing |
| The laser reduces offset responses of non-PV+ cells | Reproduced |
| The laser at sound end lowers the ODI (10 ms ramp) | Reproduced |
| The laser does not change the ODI in wild-type mice (10 ms ramp) | Reproduced |
| The laser does not change AAF activity in wild-type mice | Not reproduced |
| The laser during the tone suppresses non-PV+ cells | Reproduced |
| The laser during the tone does not change the ODI (10 ms ramp) | Reproduced |
| The laser at sound end lowers the hit rate | Blocked: data missing |
| The hit rate does not change in the two control experiments | Blocked: data missing |
| Reaction times are longer with the laser | Blocked: data missing |
| Reaction times do not differ between ramps | Blocked: data missing |
| The fast ramp evokes larger offset responses | Blocked: data missing |
| The ramp effect is already present in the MGB | Blocked: data missing |
| Best frequency in the splatter range does not enlarge the offset response | Blocked: data missing |
| Offset responses to the two ramps are correlated (rho 0.71) | Blocked: data missing |
| Onset responses are suppressed by a preceding onset, not a preceding offset | Partially reproduced (assumption) |
| The ODI does not differ between ramps at the end of the session | Reproduced |
| The fast ramp is detected better at the start of the session | Reproduced |
| The laser at sound end lowers the ODI (0.01 ms ramp) | Reproduced |
| The laser does not change the ODI in wild-type mice (0.01 ms ramp) | Reproduced |
| The laser during the tone does not change the ODI (0.01 ms ramp) | Reproduced |
| Hit or miss is decoded from offset responses above shuffled | Reproduced |
| Offset and late responses decode hit or miss better than spontaneous or sustained | Partially reproduced |
| Decoding does not differ between offset and onset windows | Reproduced |
| The Davies-Bouldin index is lowest for five and nine clusters | Not reproduced (assumption) |
| Onset-offset cells are 83.2% of AAF and 33.0% of MGB units | Partially reproduced |
| Shares of the other response classes | Partially reproduced (assumption) |
| Onset-only and onset-offset cells occupy separate places in the MGB | Blocked: metadata insufficient |
| 82% of AAF-projecting MGB cells are onset-offset cells | Reproduced (assumption) |
| MGB offset rate depends only weakly on tone duration (rho 0.05) | Reproduced (assumption) |
| AAF offset rate rises with tone duration (rho 0.25) | Reproduced (assumption) |
| Peak-to-trough times are bimodal in AAF (minimum 0.55 ms), unimodal in MGB | Partially reproduced (assumption) |
| The rise with duration is present in L2/3 and L4 | Reproduced |
| The rise with duration is present in FS and RS cells | Reproduced |
| In MGB a tone evokes an offset response, larger than noise | Reproduced |
| In MGB noise evokes no offset response | Reproduced |
| In AAF both tones and noise evoke offset responses, which differ | Reproduced |
| Sustained activity during noise is higher in L4 than in L2/3 | Reproduced |
| Offset responses to noise do not differ between layers | Reproduced |
| After tones FS offset responses are larger and faster | Reproduced |
| After noise FS and RS offset responses do not differ | Reproduced |
| With noise the offset to onset ratio is smaller in FS cells | Reproduced |
| Before sound end AAF cells fire more during noise than tones | Reproduced |
| Noise evokes an onset, suppression, rebound at 200 ms, suppression and rebound | Partially reproduced (assumption) |
| Noise offset responses do not increase with duration (rho -0.08 and 0.01) | Not reproduced (assumption) |
| In MGB removing each component evokes a response | Reproduced |
| In AAF removing each component evokes a response | Reproduced |
| The first component evokes the smallest response; the largest is the last in MGB, the second in AAF | Reproduced |
| Single MGB neurons encode one or two removals, most AAF neurons all three | Partially reproduced (assumption) |
| Offset tuning is narrow in MGB and wide in AAF | Blocked: data missing |

"Assumption" marks an outcome that rests on a choice the paper leaves open.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: the file against Dryad's SHA-256; the counts of sessions and cells against the
paper; the deposited offset rates against the spike times; the alignment of the task PSTHs to the sound
and the laser; infinite values of the ODI; units that appear more than once; which trials of a session the
decoder's matrices hold.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/solyga-2021-01.yaml`](../../attempts/solyga-2021-01.yaml).

- `reproduce_solyga_2021.ipynb`: all tested claims but the decoder's, and most of the problems found in the data.
- `decode_solyga_2021.ipynb`: the decoder of Figure 3.
- `solyga.py`: loading the files, the statistics, the paper's measures and the decoder. Other notebooks
  on this dataset can import it.
