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
| Nonlocal coding lasts 268 ms, in 49% of bouts and 23.8% of immobile time | Not reproduced (311 ms, 40.5%, 23.0%) |
| Bouts with nonlocal content are longer; prevalence stable over days | Reproduced (2 claims) |
| 7.2% of immobility is fragmented; posterior spread equal | Not reproduced (2 claims) |
| Cell activity equal in local and nonlocal bouts; animal-position cells persist | Partially reproduced (2 claims) |
| Nonlocal coding under other decoders | Reproduced (open-field variant not testable) |
| Decoded-position cells dominate; removal reduces nonlocal coding; 21.7% recruited; recruited fields not larger | Reproduced (4 claims) |
| Recruited cells are more ventral | Not reproduced |
| Nonlocal coding by location; rewards over-represented; opposite-side reward | Reproduced (1) and partially reproduced (2) |
| Head direction unchanged; decoding quality at rewards | Reproduced (2 claims) |
| Shuffled-model controls | Partially reproduced |
| Unit yield in MEC and CA1 | Blocked: metadata insufficient |
| Trial-outcome claims (10), open-field cell types | Blocked: data missing |
| CA1, SWR and MEC-CA1 claims (15) | Blocked: metadata insufficient |
| MEC LFP | Blocked: not run |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files hold no trial data and no open-field sessions. In the dual-probe sessions every unit points at
an electrode of probe 0, so MEC and CA1 units cannot be told apart. The position frame rate is stated as
51 frames/s for three mice where the spikes fit 51.7, which shifts position against spikes by about 17 s
over a session, and the 60-frame/s sessions fit 60.01 to 60.09; the notebook fits the rate in every session. Head direction is in radians labelled degrees,
and the LFP conversion is 1e6 where 1e-6 is meant.

Checks made: counts of subjects, sessions, days and units per region; the clock of position against
spikes (frame-rate scan of spatial tuning); windowed decoding against a continuous decode; the
probe orientation behind the depth below the MEC border; head direction against the direction of movement; the
estimated track against the paper's arm lengths; the two published versions hold the same files.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jones-2026-01.yaml`](../../attempts/jones-2026-01.yaml).

- `reproduce_jones_2026.ipynb`: the analysis. It takes about 50 minutes, most of it decoding.
- `xmaze.py`: loading, the track graph, the decoder, fields, recruitment and the paper's statistical
  rules. Other notebooks on this dandiset can import it.
