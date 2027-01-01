The round-2 revision is done. No outcome changed: 43 claims are reproduced, 7 partially reproduced, 5 not reproduced and 0 blocked. The verifier agreed with all 55, so nothing is under `proposed`, and it found no misreading in the claims file that needed a question to a reader.

I re-ran both notebooks in full from a clean environment and they passed (32 and 16 minutes). The conclusions match the new numbers, and `entry.py check` gives 0 errors. Nothing is committed.

## Corrected
- **`fig7-off-condition-effects`:** the lowest p for errors is 0.0511, not 0.058. The text now says why the criterion's limit still decides.
- **`fig9-single-theta-classification`:** the result now says that only 6 of 16 readings reproduce it, even with the wide definition of chance.
- **`fig4m-response-conflict-topography`:** the result now says that leaving out any one of 13 controls changes the outcome.
- **Blink rule:** its advantage over the other rule is now stated for controls only.
- **Participant 827:** the missing error value ON medication is now listed for the Figure 5 and Figure 8A to 8C claims. I removed this deviation from four claims about patients OFF medication, where it did not apply.
- **Smaller points:** I also fixed the wording on participant 820, the VEOG finding, the `fig4i` result, and the README's timing check, run times and list of fragile outcomes.

## Added
- **Processor routines:** cleaning 55 recordings with a second set of routines moves region theta by at most 0.052 dB. None of the seven near-limit outcomes I repeated changes. My earlier statement that such differences had flipped an outcome is not supported, so I removed it, and the record says so.
- **Patient 803, session 1:** the EEG holds three full blocks and one broken off after 61 correct responses. This explains the count of 301 and is a new minor finding.
- **Finding 5 (copied behaviour files):** it stays `major`, now with the reason.
- **Other outputs:** the notebook now prints the version comparison by checksum, resting tests without control 8070, Figure 8 tests without the filled-in participants, and which classifier variants fail per seed.

## Not done
- **Event timing:** it stays unconfirmed in 18 of 83 recordings: the 15 already named, plus three where shifted labels also separate the presses. The files offer no other test.
- **Run times:** I corrected them in `README.md` and `entry.yaml` after the final run. The notebooks and helpers are unchanged since then, but the next `entry.py run` will execute everything again.
