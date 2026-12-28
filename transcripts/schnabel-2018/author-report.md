I finished steps 1 to 5 and ran the handover (step 6). Of the 24 claims, 11 were reproduced, 6 partially reproduced, 1 not reproduced and 8 blocked. `entry.py all` passes with 0 check errors, the notebook runs in 13.9 min, and the handover package is in `executed/schnabel-2018/handover/`. Nothing is committed. The work is in `entries/schnabel-2018/` (notebook, `fg.py`, README, `entry.yaml`, requirements and lock file) and `attempts/schnabel-2018-01.yaml`.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| The 7 beh-* claims | blocked, `data_missing` |
| rf-size-and-centering | blocked, `data_missing` |
| fig2e-example-site | partially reproduced: figure > ground has p = 0.03 before correction but 0.17–0.26 after Bonferroni; the early edge vs figure comparison has p = 0.009 |
| fig3b-figure-late | partially reproduced: the late effect holds (p < 0.001), but the early window is also significant (p 0.0004–0.03; paper 0.144) |
| fig3b-edge-late | partially reproduced: same pattern (early p 0.0003–0.001; paper 0.058) |
| fig3e-dprime | not reproduced: 0.65 and 0.245 per recording site, against 0.79 and 0.31 |
| fig3a-hole-delayed-response | reproduced |
| latency-visual-before-modulation | reproduced: 53.6, 70.7 and 74.6 ms, against 52, 70 and 72 |
| latency-edge-equals-figure | reproduced |
| fig4ab-single-units, fig4cd-single-unit-hole | reproduced: 85 and 59 units, t-values match the paper to the first decimal, 24 of 59 hole units |
| fig5a-sustained-deep, fig5a-laminar-hole | reproduced |
| fig5b-laminar-figure-ground, fig5b-laminar-edge | partially reproduced: the layer effect holds, some Bonferroni post hoc tests fail |
| fig6a-csd-feedforward, fig6b-figure-sink-l23, fig6d-hole-csd | reproduced |

No outcome rests on an assumption, and none depends on the seed.

**2. The dataset, assumptions and questions**

The dataset has one published version, v1 (DOI 10.25493/NHHM-1S5), so I pinned it. It also holds the authors' MATLAB code. Run as a variant, that code gives the paper's laminar statistics exactly (F(1.36, 38.1) = 6.38, p = 0.0094) and d' of 0.796 and 0.304. It does this by departing from the Methods: an SNR threshold of 3 instead of 2, d' computed on layer averages instead of recording sites, a 100 µm CSD spacing instead of 200 µm, two single units excluded by hand, and missing layer values filled with the mean. That is why the claims-file readings give the partial outcomes above.

Findings about the data:
- **Major:** `channeldepth.mat` applies each penetration's depth-alignment shift with the wrong sign. It doubles the spread of the L4 sink depth across penetrations instead of reducing it.
- **Major:** the stored trial averages are not the averages of the stored trials (median correlation 0.93).
- **Major:** the receptive-field mapping, the checkerboard CSD and the eye traces are not deposited.
- **Minor:** the behaviour data are not public; the per-trial data start only 100 ms before onset, so the Methods' 200 ms baseline can't be taken; trial codes 1, 2, 11 and 12 are undocumented; there are undocumented NaN segments; a few sorted clusters appear under two or three channels.

I made no assumptions, asked the paper's authors no questions, and asked no reader any questions.

**3. Where the protocol was unclear**

1. The authors' code is deposited in the dataset, but the paper does not link it. The protocol only covers "code the paper links". I treated it as the paper's code, used it only for details the paper and claims file leave open, and cited each use.
2. When the claims file's readings all agree but the authors' code gives a different outcome, the protocol doesn't say what decides. I kept the outcome the criterion's readings give and showed the code's result as a variant in the notes.
3. It doesn't say how many bootstrap resamples to use under the four extra seeds. I used 500 under the claim's seed and 200 under each of the others, to keep the run time down.
4. Some readings the claims file names can't be applied: the 0 to 80 ms SNR reading keeps almost no channels. I showed the result and left that reading out of the judgement.

**4. Runtime and failures**

The run went from 19:21 to about 21:06 UTC. The notebook takes 13.9 min and peaks at 0.6 GB of memory. Nothing failed. Untracked dotfiles and a `scripts` device file appeared in the repo root before I started; they come from the sandbox, not this run, and I left them alone.
