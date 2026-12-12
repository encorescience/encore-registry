I've finished the attempt on jones-2021 against DANDI:000165 version 0.211118.1526. The entry, the record (`attempts/jones-2021-02.yaml`) and the verifier's package are all written, and `tools/entry.py check` reports 0 errors. The notebook passed `run` in 30 min. Nothing is committed.

The two log-transform readings gave the same outcome on every claim, so no outcome rests on that choice and none is marked `assumed`.

**1. Outcomes (42 claims)**

| Outcome | Claims |
|---|---|
| Reproduced (5) | fig3f-swr-frequency-pv, figs2a-swr-size-pv, tables2-detection-unchanged, fig6f-fg-coherence-unchanged, figs5-theta-coherence-frequency |
| Partially reproduced (5) | fig2ef-csd-sr, fig3g-sw-amplitude-pv, fig6g-fg-frequency-sst, figs4h-fg-theta-modulation-pv, tables4-genotype-baseline |
| Not reproduced (29) | fig3b, fig3c, fig3d, fig3e, swr-longer-100ms-sst, tables2-rest-sg-pv, fig4d, fig4e, figs2cd, ca3-swr-overlap (33.3% against a band starting at 33.46%), figs3-ca3-swr-pv, figs3c, figs3-dentate-spikes, fig5b, fig5d, fig5e, fig5f, fig5g, fig6b, figs4e (R² close to the paper's but the correlation is positive, not negative), fig6e, fig6h, figs5-theta-power-ca1, figs6-double-like-pv, figs6-double-unlike-sst, figs6-empty-vector-control, running-speed-unchanged (p = 0.043), tables6-sex-swr-size, sex-stratified-effects |
| Blocked, data_missing (3) | fig1-tables1-expression, figs1ef-exvivo-cno, tables2-fast-ripples-pv (the deposited LFP is 0.1–300 Hz at 1 kHz) |

**2. What I found about the dataset**
- **Critical: MUA clock.** In most home cage sessions the MUA spike times are not on the LFP's clock. In 316 sessions with a clear peak, the median offset is −122 ms, 286 of them are off by more than 20 ms, and offsets reach 1.5 s. As deposited, MUA barely rises during SWRs (0.44 SD in CA1); after moving each session's spikes by its offset it rises to 1.69 SD.
- **Critical: duplicate.** Session Chakotay01 is deposited twice with identical samples; I counted it once.
- **Major: no vehicle sessions.** Four cohort 2 mice (Beverly, Worf, Picard, Riker) have only CNO sessions, numbered 8–17. This is why only 14 of 16 mice per genotype enter the paired tests.
- **Major: cohort 3 treatment order.** Days 1–3 are labelled vehicle and days 4–6 CNO, where the paper says treatments alternated. 146 of the 170 track sessions share one start date.
- **Major: position clock not established.** Position tracks end up to 2160 s before or 1229 s after the LFP, and in track sessions theta amplitude follows speed at lags away from 0 in most sessions. This is consistent with offsets but does not prove them.
- **Minor:** every session description says "after CNO injection", vehicle sessions included; the "mua" electrode tags often do not mark the highest-MUA site; session lengths differ from the paper (25 min against 60 and 30).
- **About the paper's code:** `calcSWamp.m` takes the sharp-wave envelope at two samples 200 ms outside each SWR, not the maximum during it as the Methods say.
- **Questions for the authors** (recorded as a `methods_unavailable` finding):
  - what Table S2's rest SG power is, since neither reading's units match 109.51 µV²;
  - whether SWRs were counted at 3 SD or 5 SD;
  - which vehicle session was used to z-score a CNO session that had none the day before;
  - what threshold decided that a feature was log-transformed.
- **Assumptions:** none affects an outcome; the skewness threshold of 0.5 for reading (a) is stated in the helper.
- I asked a reader no questions. I did not come across any earlier attempt.

**3. Where the protocol was unclear or did not fit**
1. Some criteria name only one partial case: fig5f's partial case is "CA1 only", and fig6e's partial case requires the CA1 parts. In both, the effect held in CA3 and DG but not CA1. I applied the criterion strictly and recorded not_reproduced, saying in the notes that the effect holds in two of three regions.
2. When the data contradict their metadata, as with the MUA clock, the protocol says to trust the data but not which version to judge on. I judged on the data as deposited and showed the realigned result as a variant.
3. For variants outside a full Holm family I used the claims file's sufficient rule (p < 0.05/24 or 0.05/36 is significant, p ≥ 0.05 is not), and labelled anything between as "between".
4. The paper's unpaired comparisons (vehicle baselines, sex) use feature ~ group + (group|animal), whose random slope cannot be estimated when each mouse is in one group. I fitted a random intercept only.
5. The genotype likelihood-ratio test uses 9 degrees of freedom as Table S3 gives, although only 6 are identifiable; the notebook prints both.
6. The CSD comparisons exist only for cohort 1, so the PV-vs-SST rest family has 24 comparisons and the others 22. I applied Holm over the comparisons actually computed.
7. Because the "**Result:**" cells change the entry, they have to be written before the final run, which forced two extra full runs of about 30 min each. The second added two claim tags to cells shared by two claims.

**4. Runtime and failures**
- The notebook takes 30 min, 24 min of it streaming 98 GB; peak memory is 1.5 GB per worker.
- The first full run failed at the 60-min cell limit. The locked environment's Python 3.13 sent a HEAD request that S3 refuses with 403, so every file failed and was retried. I switched to a ranged GET request and added network timeouts.
- After that, three full runs passed with identical outputs, and no fits failed.

Files are in `entries/jones-2021/`:
- `reproduce_jones_2021.ipynb`
- `interneurons.py`
- `interneurons_stats.py`
- `README.md`
- `entry.yaml`
