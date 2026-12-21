I answered the one open question and changed the claims file.

**fmri-togetherness-main-effects** (changed): The criterion now requires only reading (a), each factor's contrast averaged over the other. The paper reports one p per factor ("faced toward each other than when they faced away ( p < 0.001)"). Its own Supplementary Table 2b lists the Tukey pairwise gaze contrasts within each synchrony level at p = 0.0060 and 0.0020, so the text's p < 0.001 can only mean reading (a). The four-cell pairwise contrasts (reading (b)) are still reported and compared with that table. I answered from the paper alone, without reading the script.

`python tools/claims_check.py` reports 0 problems, and both YAML files parse. Nothing is committed, and only `claims/cross-2024.yaml` and `questions/cross-2024.yaml` were modified.
