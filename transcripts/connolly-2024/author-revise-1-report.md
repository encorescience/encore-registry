The round-1 revision of `connolly-2024-01` is finished, and no outcome changed: all 20 claims stay blocked as `data_missing`, as the verifier also judged. The final run of the entry passed with 0 errors in 288 s, and the attempt record matches its schema. Nothing is committed.

## Fixes to `epc-sessions-blocks`
The female's counts are the same as before: 26 blocks on 8 days, 23 of them at one of the paper's pulse rates. The evidence behind them is stronger:

- **Train period (problem 1):** the block finder now searches every period from 9 to 12 s, and all 26 blocks come out at 10.5 s. The analog input `ainp1` pulses with the stimulator and independently picks out the same 26 files.
- **2020-10-30-004 (problem 2):** this is not a missed block. Its trains start every 22 s, and the pulse rate changes from train to train.
- **Continuous stimulation (problem 3):** 2021-03-01-006 is now listed, with 21.6 min at 144 pulses per s.
- **Penicillin days (problem 4):** treating a day with a block as a penicillin session is now stated as an assumption.
- **The "7 ms" blocks (problem 5):** they run at 144 pulses per s, which is none of the paper's settings. What they were is a question for the paper's authors.
- **Wide and Dual Ring (problem 6):** I narrowed the earlier statement. Each has at least 3 blocks if the 31 Hz blocks form three or four groups, but the data do not fix the number of groups.
- **Helper code (problems 7, 8 and 10):** settings are now assigned by pulse rate, the artifact is printed for each contact, and the start time of split recordings is handled.

## Other changes
- **Draft duplicates (problem 9, rated critical):** the stored size of every chunk matches in all 78 pairs. All stored bytes match in the 10 pairs I read in full.
- **Comparison with the paper's tables:** they imply 21 to 25 blocks for this animal, and 23 were counted.
- **New finding, number 11:** two headings in Table S5 are swapped, and its value of 2.20 seizures per min does not fit Table 2.
- **Analog inputs:** I added a plot of them, as the report asked.

## Not done
- **No reader question (problems 11 and 12):** these concern how the claims file words its criteria. The verifier found no misreading of the paper that changes how a claim is judged.
- **No seizure detector:** the paper gives no detection rule, and the verifier agreed with leaving it out.
- **Duplicates not read in full:** the other 68 pairs were compared by chunk size, start time and length only.

The changes under `tools/` were there before I started, and I left them alone.
