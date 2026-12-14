I gave the one paper a verdict in `papers/match/001611.yaml`, and the file passes `tools/paper_match.py validate`.

- **doi:10.48550/arxiv.2510.04084** ("Bridging integrated information theory and the free-energy principle in living neuronal networks"): **primary**.
  - **Deciding evidence:** the paper's Data availability section says: "Processed spike data and stimulation conditions … have been deposited in the DANDI Archive", and cites DANDI:001611 version 0.260611.0634.
  - **Sizes agree:** the paper reports 27 experiments and n = 2,700 sessions, and the archive metadata describes 27 experiments × 100 sessions = 2,700 files.
  - **Other datasets it names:** the Zenodo records the checks flagged hold derivatives computed from these spikes (19901678, 20625764) and code (20625936, 8139515). None of them holds separate recordings, so the verdict is not `partial`.
