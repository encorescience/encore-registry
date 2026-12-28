I wrote verdicts for all four papers in `papers/match/ebrains-93yq-6qm.yaml`, and the validator passes. None of them had a verdict from the checks.

- **doi:10.1093/cercor/bhz324: `primary`.** The paper studies how acetylcholine acts on layer 6A pyramidal cells in rat barrel cortex, using single and paired patch-clamp recordings. The dataset's folder "Acetylcholine modulation in S1 cortex layer 6" has matching contents: dose-response curves, paired L6A recordings, and a nicotinic analysis. The dataset also has a "FoxP2 neurons in S1 cortex layer 6" folder that none of the four papers covers.
- **doi:10.1093/cercor/bht274: `other_data`.** It studies adenosine "throughout all layers of rat prefrontal and somatosensory cortex" in P24–46 rats. The dataset has no adenosine experiments.
- **doi:10.1093/cercor/bhw243: `other_data`.** Its abstract (from Europe PMC, since there is no text under `paper/`) covers adenosine in "cortical layer 4 (L4)" connections. The dataset holds only layer 6 recordings.
- **doi:10.1073/pnas.0810062106: `other_data`.** This is a 2009 study, and its abstract (also from Europe PMC) says "ACH persistently inhibits layer 4 (L4) spiny neurons". The dataset's acetylcholine recordings are from layer 6 and dated 2019. bhz324 cites this paper as earlier work.

None of the three `other_data` papers names a data repository, so I left `data_in` empty. I looked only at folder and file names in the archive listing and opened no data files.
