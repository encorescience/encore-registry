The attempt on nossenson-2016 is finished: all 25 claims were tested and none is blocked. 16 are reproduced, 7 partially reproduced and 2 not reproduced; 9 outcomes rest on an assumption. The entry runs clean in 53 minutes, its checks give 0 errors, and the handover is built. I have not committed or verified anything.

## 1. Outcomes

"Assumed" marks an outcome that rests on a method choice the paper leaves open.

| Claim | Outcome | Assumed | Main number |
|---|---|---|---|
| outliers-in-13-of-20-files | Not reproduced | | 19 of 20 |
| fig4-wider-histogram-during-stimulus | Reproduced | | 20 of 20, SD ratio 1.08 to 1.49 |
| fig4-gaussian-shape | Reproduced | yes | at least 91% overlap with a Gaussian |
| mean-response-near-zero | Reproduced | | 0.144 (paper 0.141) |
| fig5-variance-peak-and-plateau | Reproduced | | 20 of 20 |
| fig5-variance-undershoot-after-offset | Partially | | 12 of 20 in the data |
| fig5-model-fits-variance | Partially | | undershoot in the data in 12 of 20 |
| fig6-energy-noise-falls-with-memory | Reproduced | yes | 0.43, 0.22, 0.12 uWatt |
| fig6-likelihood-ratio-flat-baseline | Reproduced | | 0.058 against 0.071 to 0.096 |
| fig6b-shapes-after-onset | Reproduced | | peaks at 18, 68, 453 ms |
| fig6b-likelihood-ratio-drops-at-offset | Reproduced | | half fall in 7.7 ms against 10.8 to 147 ms |
| fig7a-model-detector-90-percent | Not reproduced | yes | PFA 0.0029 (paper below 5E-6) |
| fig7a-energy-detector-90-percent | Reproduced | | PFA 0.0075 (paper 0.007) |
| fig7-energy-near-optimal-from-one-percent | Reproduced | | largest gap 0.029 (limit 0.044) |
| fig7-long-memory-lags | Reproduced | | joins at 0.197 (paper 0.2) |
| fig8-outlier-saturates-model-detector | Reproduced | | flag on 412 ms against 257 ms |
| fig9a-energy-better-with-outliers | Reproduced | | PFA 0.0014 to 0.0059 |
| energy-detector-less-affected-by-outliers | Reproduced | yes | file 5 loss 0.97 against 0.19 to 0.58 |
| fig9b-model-better-after-removal | Partially | yes | falls below by at most 0.0003 |
| fig9b-detection-at-low-false-alarm | Reproduced | yes | 0.928 and 0.198 (paper 0.955 and 0.183) |
| outlier-removal-restores-roc | Partially | yes | 14 of 19 |
| model-better-in-19-of-20 | Partially | yes | 16 of 20 at best |
| gap-large-only-at-low-false-alarm | Partially | yes | 18 of 20 (19 needed) |
| recording-1-mixed-result | Partially | | crosses at 0.035 with Ts/2 (paper 0.5) |
| recording-1-lower-performance | Reproduced | | lowest of 20 |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Voltage scale:** headers say "volt, scale 1", but the values are integer counts. The conversion is only in the authors' code, and files 15 to 19 are about five times larger with no stated gain (major).
- **Missing channels:** files 7 to 12 hold one electrode channel and files 13 and 14 hold three, where four are documented (major).
- **No animal identity:** nothing links the recordings to the paper's 8 rats (major).
- **Stimulus channel:** in files 1 to 9 the stimulus times are in channel 9, not the documented channel 2 (minor).
- **Sampling rate:** it runs from 10 to 41.7 kHz, where the paper says 15 kHz (minor).
- **File 20:** it is listed as a tetrode recording but has eight electrode channels (minor).

All recordings match the archive's checksums, and no trace is deposited twice.

**The assumption that matters most** is the Kalman gains of the model based detector, which I took from the authors' code. Those gains drop a noise term that the paper's own covariance model has.
- With the full gains, the 90% claim in file 15 would be reproduced (no false alarms at all).
- With the same full gains, file 5 detects nothing at PFA 1.178E-4, where the paper reports 95.5%.
- The notebook shows both sets of gains.

**Questions for the paper's authors** (recorded as findings)
1. Which Kalman gains produced the figures?
2. Over which PFA range were the ROC curves compared, and were the first 10 stimuli scored?
3. How was the noise level in Figure 6 judged?
4. How was "Gaussian-like" judged?
5. How were the 13 files with outliers identified? A limit of 8 SD, or of at least 3 samples, gives 13.

**Questions for a reader:** none. I found no misreading in the claims file.

## 3. Where the protocol was unclear or incomplete

1. **Code inside the dataset.** The reader could not open the authors' code because it is one of the dataset's files, so the claims file leaves open details the code settles. I read it and followed it where the paper is silent.
2. **When any matching reading is enough.** The protocol says this for reported numbers, but asks for agreement or an assumption for method details, and some choices are both. I accepted any match for reported numbers or where the criterion says "under one reading", and used an assumption elsewhere.
3. **Code that conflicts with the paper's model but not its text.** The precedence rule does not cover this. I assumed the code's gains and ran the full gains as a variant.
4. **"Better at every PFA" has no tolerance.** Reversals of 0.0003 count as failures. I applied it strictly and also reported counts that allow 0.01.
5. **No partial outcome in some criteria** (for example fig5-model-fits-variance and fig9b-model-better-after-removal). I used the protocol's general definition, "holds only in part".
6. **`measured` when no reading matches.** The rule covers only several matching readings. I recorded the highest count for model-better-in-19-of-20, and the crossing with the first-listed detector for recording 1.
7. **"Pin a published version"** does not fit CRCNS. I used `unversioned` and listed the MD5s in the header, as the archive's page says.
8. **Runtime target.** Ten minutes is not reachable for this detector. I stayed under 60 by leaving files 10 to 12 out of the variant runs (full gains and the authors' own pipeline).
9. **Any text edit forces a full rerun.** Correcting one number in a conclusion cost 53 minutes.

## 4. Runtime and failures

- **Runs:** the notebook ran cleanly twice, in 53 minutes each. The first run showed a wrong number in one conclusion (6.4 SD, should be 6.2), so I corrected it and reran. No outcome changed.
- **Fits:** 5 of the 20 maximum likelihood fits stopped at the limit of 150 iterations; none failed.
- **Untracked files:** `git status` also lists sandbox placeholders at the repository root, such as `.bashrc`, `.vscode` and `scripts`. They are not part of this work and should not be committed.

The work is in `entries/nossenson-2016/` and `attempts/nossenson-2016-01.yaml`, with the handover in `executed/nossenson-2016/handover/`.
