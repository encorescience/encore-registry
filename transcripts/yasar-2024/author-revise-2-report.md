The round-2 revision is done: no outcome changed and none is proposed. The verifier agreed with all 40 outcomes: 15 reproduced, 7 partially reproduced, 4 not reproduced and 14 blocked. The notebook re-ran cleanly in 212 s, the entry check gives 0 errors, and the claims file is untouched. Nothing is committed.

**The Source Data file is now readable.** Earlier rounds could not download it. The publisher's site still answers 503, but [PMC's open-access mirror](https://pmc-oa-opendata.s3.amazonaws.com/PMC11156863.1/41467_2024_49226_MOESM7_ESM.xlsx) serves it, and its checksum matches the one PMC lists. It holds author-computed values or plotted traces for most of the 13 claims blocked as `data_missing`:
- signal-to-noise ratio (SNR) per unit
- distances between units
- waveform correlations and mean differences
- the traces of Figure 3a

Those claims stay blocked because the protocol leaves a change that needs a new analysis to a new attempt. I recommend starting one. The notes of the affected claims say what the file holds, and no result here uses it.

**Corrected**
- All six sentences the verifier found unsupported are fixed, along with the same errors in the summary, README and notes.
- **Omissions:** the 7.87 MOhm reading at contact 145 is now reported. The paper's code leaves that contact out of sorting, and it is above 5 MOhm in 17 of 25 sessions. The effect of assigning boundary bins by their middle is stated, and the README marks which outcomes rest on an assumption.
- **Finding 4** (ripples probably listed twice) is now rated major, as the verifier advised. Both critical ratings were confirmed and stay.
- **Finding 1** misquoted the archive's description of the histology files. I found this while checking and fixed it.

**Added**
- The notebook now prints the archive's description of the histology sample files and quotes the code comments and sorting files that the verifier could not check.
- There is a new question for a reader: the 2.9 threshold of Figure 5f is the mean alone, not the mean plus s.d.
- Round 2 is recorded for all 40 claims and three findings. Round 1 now says that its cell numbers refer to the older notebook.

**Not done**
- Rat 1's spikes are not in the Zenodo record, so claims tested on Rat 2 alone still do not test the paper's pooled values.
- What the paper means by "significant", "stable" and "primarily" is still a question for its authors.
