I've revised `murris-2021-01` for the round-2 report. No outcome changed and nothing is under `proposed`, so no third round is needed. The record still has 32 claims reproduced, 1 partially reproduced, 1 not reproduced and 3 blocked. The entry check gives 0 errors, the handover is built, and nothing is committed.

**The entry was not re-run as one clean pass.** `python tools/entry.py all` hit the two-hour limit on a single command here:
- **What ran:** it finished four of the five notebooks. I ran `tsnr.ipynb` separately in the same environment, and it finished without errors.
- **State of the copies:** every executed copy matches the current code. Two result sentences, in `classify_pixels` and `classify_alexnet`, were corrected afterwards, so their executed copies and the handover show the older wording.
- **Still needed:** there is no clean-run stamp, and `executed/murris-2021/result.json` is left over from the previous run. The repository check needs to do a full run.

## Added
- **Temporal SNR (`tables6`):** I ran every combination again with the paper's 128 s high-pass filter, with and without the first five volumes, and under four more registration seeds. In all 150 combinations at least one of the four tests has p < 0.05, so "not reproduced" holds. The text now says the disagreement with Table S6A is mainly in the p values.
- **Conjunction peaks (`figs6a`):** all eight are extremes of the deposited map, which had been stated without being shown.
- **Outputs behind findings 2, 5, 7 and 14:**
    - the visual betas of the duplicated patches
    - the kind of text in the broken map file
    - the list of deposited fMRI files
    - the paired model's script
- **Questions for a reader:** two, on the type of bootstrap for the two `tables4` claims. With the authors' `lm.boot` and the claims' own seeds, both outcomes would change. The notes, notebook and README now say so.

## Corrected
- **Text errors:** the variant of the Figure 2C tests adds four tests, not seven. The README running times and the round-1 reasons are also fixed.
- **Pixel classifier:** the verifier read a lowest value of 99.0%, and this run gives 98.9%. Rounding moves these values by up to 0.1 point between machines, so the text gives both.
- **AlexNet notebook:** the five-seed runs are now in `classify_alexnet_seeds.ipynb`. The main AlexNet notebook still took 59 minutes, just under the one-hour limit.

The round is recorded with the verifier agreeing on all 37 claims and on the one critical finding.

## Not done
- **tSNR definition:** Table S6B cites Supplement 3 of Murris et al. (2020). That paper's main text does not define tSNR, and I could not open the supplement. It is now part of the question to the authors.
