Round 2 is answered. No outcome changed and nothing is proposed for a third round: the verifier agreed with all 25 (21 reproduced, 2 partially reproduced, 2 not reproduced). `entry.py all` passes in 37 minutes from a clean environment, and I checked the conclusions against that run. Nothing is committed.

## Corrected
All 14 sentences the verifier questioned are fixed, or now have the missing output behind them. The ones that matter most:
- **`homogeneity-bootstrap`:** the label is now "assumed test and filter". The text says the paired test gives not reproduced under filter readings i, ii and iii. It also mentions S7 non-target, and that the equal-count check may lose power because it tests fewer epochs.
- **Table 1, S6:** the claim that it rests on misaligned epochs is now limited to the AUC, because the P300 latency does not support it.
- **Authors' epochs:** they are closest to Table 1 in N150 amplitude as well as AUC. The N150 difference is systematic, not larger.
- **`fig7a-em-dichotomous`:** the text now says that the features used are neither of the claims file's two readings, what each reading gives, and that the margin is thin.
- **Round-1 record:** the parts of the verifier's reasons that were missing are added.

## Added to the notebook
- The outcome of every homogeneity test combination, and the p-values with 29 channels.
- The power above 8 Hz for all 13 subjects. It is 5.4 to 20.9% in the authors' epochs and 0.8 to 1.8% under the adopted filter. The record had given only S6's 6.0%.
- The band each filter passes, the time each S3 run spends at the amplifier's limit, and when LLP sentences touch 50%.
- The slow-starting EM sentences for all five seeds. Four of the eight are slow under every seed, so the claim's "depending on its random initialisation" is seen in only four sentences. The criterion does not test that part, so the outcome stands.

## Not done
- **Open questions for the paper's authors:** which filter is behind Table 1, whether the EM features were normalised, and why P2 and P3 are low in Figure 2.
- **Reader questions:** none added, as the verifier found no misreading of the paper's text. It could not check the claims file's figure readings.
- **Critical findings:** none is rated critical, so the round has no `findings` entries.

The paper should still be listed on Zenodo 192684 as well, as I reported after round 1.
