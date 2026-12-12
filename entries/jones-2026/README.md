# Aery Jones, Lee, Coulter & Giocomo (2026) from dandiset 001701

Tests the findings of [Aery Jones et al. (2026)](https://doi.org/10.1038/s41593-026-02232-0) that can be
tested on [DANDI:001701](https://dandiarchive.org/dandiset/001701/0.260120.0303), the version the paper
cites. It holds 218 X-maze sessions of 12 mice with position, head direction, sorted units and one LFP
channel per probe. A state space decoder of MEC spiking is re-implemented and run on the 114
single-probe sessions of 7 mice.

| Claim | Outcome |
|---|---|
| Mice are immobile about a quarter of the session, and pause at the arm ends | Reproduced (2 claims) |
| MEC decodes locally during movement and nonlocally during immobility | Partially reproduced |
| Nonlocal coding lasts 268 ms, in 49% of bouts and 23.8% of immobile time | Not reproduced (290 ms, 43.1%, 25.4%) |
| Bouts with nonlocal content are longer; prevalence stable over days | Reproduced (2 claims) |
| 7.2% of immobility is fragmented; posterior spread equal | Reproduced (fragmented share, on days 1 to 10) and not reproduced (spread) |
| Cell activity equal in local and nonlocal bouts; animal-position cells persist | Reproduced (cell activity) and partially reproduced (cells persist) |
| Nonlocal coding under other decoders | Reproduced (open-field variant not testable) |
| Decoded-position cells dominate; removal reduces nonlocal coding; 21.7% recruited; recruited fields not larger | Reproduced (4 claims) |
| Recruited cells are more ventral | Partially reproduced |
| Nonlocal coding by location; rewards over-represented; opposite-side reward | Reproduced (location), partially reproduced (rewards) and not reproduced (opposite-side reward) |
| Head direction unchanged; decoding quality at rewards | Reproduced (2 claims) |
| Shuffled-model controls | Partially reproduced |
| Unit yield in MEC and CA1 | Blocked: metadata insufficient |
| Trial-outcome claims (10), open-field cell types | Blocked: data missing |
| CA1, SWR and MEC-CA1 claims (15) | Blocked: metadata insufficient |
| MEC LFP | Blocked: not run |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files hold no trial data and no open-field sessions. In the dual-probe sessions every unit points at
an electrode of probe 0, and the MEC units are among them under hippocampal and fibre-tract locations, so
MEC and CA1 units cannot be told apart. The position frame rate is stated as 51 frames/s for three mice
where the spikes fit 51.70, which shifts position against spikes by about 17 s over a 20-minute session,
and as 59 for three sessions where they fit 60.00; the sessions stored at 60 frames/s keep their rate but
are offset from the spikes by a median 0.27 s. The notebook fits the rate and offset in every session.
Head direction is in radians labelled degrees, and the LFP conversion is 1e6 where 1e-6 is meant.

Checks made: counts of subjects, sessions, days and units per region; units per electrode by label and
rate maps matched across days; the clock of position against spikes (rate and offset fitted from spatial
tuning in the first and last 600 s); the sample side from the poke sequence; windowed decoding against a continuous decode; the
probe orientation behind the depth below the MEC border; head direction against the direction of movement; the
estimated track against the paper's arm lengths; the two published versions hold the same files (paths, sizes and blobs).

Four outcomes changed in a third verification round, which agreed with the changes proposed after the
second (the fragmented share, cell activity, ventral recruitment and the opposite-side reward). The attempt record, with the reasons and the differences
from the paper's method, is
[`attempts/jones-2026-01.yaml`](../../attempts/jones-2026-01.yaml).

- `reproduce_jones_2026.ipynb`: the analysis. It takes about 50 to 60 minutes, most of it decoding (50 in the last run, 62 in the one before with slow reads from the archive).
- `xmaze.py`: loading, the track graph, the decoder, fields, recruitment and the paper's statistical
  rules. Other notebooks on this dandiset can import it.
