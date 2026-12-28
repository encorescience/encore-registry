The round-1 revision of `mittag-2022-01` is finished, and no outcome changed. The clean re-run passed in 957 s, the entry checks report 0 errors, and the conclusions match the new numbers. Nothing is committed.

## Outcomes
- **`sec32-reliable-assr`:** still reproduced, on an assumption. It is now worded as a weak but detectable response in the one deposited infant. The notebook no longer treats the paper's "high signal-to-noise ratio" as an open question and says it is not supported.
- **The other 20 claims:** still blocked as `data_missing`. The verifier agreed with all 21 outcomes.

## What the new outputs show
- **Signal-to-noise:** power along the modulation rate is 1.72 times noise over the temporal sensors.
- **Negative controls:** all four main values exceed the largest of 200 averages at false triggers. In the empty-room recording, the four tests never passed together in 10 sets.
- **Single epochs:** this reading passes only because of the largest epochs. Without the single largest one, the correlation falls below its reference, so this reading alone would not support the claim.
- **Sensor type:** magnetometers alone and gradiometers alone both pass.
- **Detection limit:** an added signal of 0.2 fT/cm is found in 97% of averages, and one of 0.1 fT/cm in 11%.
- **Locking per hemisphere:** rows that carry no information are now labelled. Of 12 whole-sweep values, 7 have p below 0.05, and 1 does after correction.
- **Infant's identity and silent interval:** both are now discussed. The ears are 10.7 cm apart, against 16.5 cm in an adult template.

## Added beyond the report
Before tSSS (the paper's interference-removal step), the recording holds a signal locked to the sound with a 10 to 20 ms lag, strongest outside the temporal sensors. This looks like interference from the sound equipment. After tSSS the lag is 40 ms and the response is mainly temporal, which supports the outcome. I recorded this as a new minor finding, number 9, at the end of the list.

## Not done
- **Cardiac projectors:** unchanged, because the result holds without them.
- **Decision rule fixed on faulty code:** this can't be verified after the fact, so it stays disclosed.
- **Sample membership and age group:** only the paper's authors can say whether this infant is in the final sample. The question is in the claim's notes.
- **Question for a reader:** none added, because the verifier found no misreading of the paper.

The notebook now takes 16 minutes instead of about 7, mostly from the added controls. That is over the ten-minute aim but well under the limit.

`git status` also lists untracked files such as `.bashrc`, `.mcp.json` and `scripts`. I did not create them, and most look like sandbox placeholders, so the commit should include only the five modified files.
