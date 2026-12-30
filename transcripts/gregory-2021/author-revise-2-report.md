## Round 2 revision of `gregory-2021-01`

**Outcomes:** none changed and none is proposed for change. The verifier agreed with all 30: 24 reproduced, 4 partially reproduced, 2 not reproduced. The entry re-ran without error in 389 s, its checks pass, and the conclusions match the new outputs. Round 2 is recorded for every claim. No finding is rated critical, so the round has none to record.

### Added
- **ERP data on OSF:** the file list is now printed. The project has a folder named "ADAN EDAN ERP Data", but it is empty, so it cannot settle the ERP time zero. Finding 8 now says so and asks the authors for the data.
- **Reruns of the other "no difference" claims:** these are cue-shift alpha, eye contact, the alpha interaction and the probe. All hold in the 47 participants, but each has at least one rerun with P below 0.05. The lowest is 0.023, for the alpha interaction without the three participants with cut-off blocks. This is new finding 15.
- **Signal before the cue moves:** with time zero at 2.5 s, the ADAN window falls before the cue shift. In eight raw recordings the lateral signal there is +0.8 uV unfiltered and -9.3 uV after the band-pass filter. The paper's reversed ADAN could therefore come from the filter, if that was its time zero.

### Corrected
- **EDAN:** the note, conclusion and README now give the significant interaction at 2.5 s. Under that variant the claim would not be reproduced.
- **Cue-shift theta:** the note now lists the reruns that pass 0.05 but not 0.025.
- **Finding 7:** the 10 trials rejected by eye in sub-02 and in sub-07 are practice trials, so only sub-36 lost main trials that way.
- **Finding 1:** it now says that running the filter in both directions is FieldTrip's default, not something the scripts state.
- **Wording:** the overstated summary sentences and the smaller slips are fixed.
- **Round-1 reasons:** the two passages the verifier said were cut short are restored.

### Not done
- **Comparison with FieldTrip:** it needs MATLAB, so the common threshold and the minimum of neighbours remain unchecked against it.
- **Claims file:** its opening comment says the OSF project holds ERP data, which is true of the folder but not of any file. I left it, because it is not a misreading of the paper, and for the same reason I asked no reader question.
