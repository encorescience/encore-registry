# Bonnevie et al. (2013) from Dryad bk3j9kd6d

Tests the findings of [Bonnevie et al. (2013)](https://doi.org/10.1038/nn.3311), "Grid cells require excitatory
drive from the hippocampus", on [Dryad bk3j9kd6d](https://doi.org/10.5061/dryad.bk3j9kd6d), version 41436. The
claims, their expected values and how each is judged are in `claims/bonnevie-2013.yaml`; the outcomes are in
`attempts/bonnevie-2013-01.yaml`.

Of 41 claims, 11 are reproduced, 19 partially reproduced, 4 not reproduced and 7 blocked, as the dataset has no
hippocampal cells, EEG, histology distances or images. The main effects are present: after muscimol, grid scores
collapse, directional tuning rises and firing rates fall to about 59% of baseline. By 6 h or 24 h grid scores return to
the value the paper gives, still below the same cells' baseline.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

- `reproduce_bonnevie_2013.ipynb`: the data checks and every tested claim but one.
- `model_bonnevie_2013.ipynb`: the attractor network, driven by nine recorded paths.
- `gridmusc.py`: loading and measures. Its docstring says where each parameter comes from.
- `attractor.py`: the network.

Checks made on the data. Counts of cells, rats, sessions and regions against the paper; box widths against the tracked
range; the clock shared by spikes and positions; units that share spikes, over all 301 files; recordings deposited twice; the
angle between the two LEDs and the direction of movement; the classes computed here against the deposit's marks; the fields
of all 301 files and the text of the figure file; time zero, the clock of the 31 sessions of the sample, and lost LED samples.

Main differences from the paper. The shuffled threshold for grid cells, recomputed as the Methods describe, is 0.416
and not the printed 0.184. The difference is not explained, and every claim on the recorded cells that uses the
threshold is run with both. The paper does not say how it cut its 10-min blocks. They are cut at clock time here;
under three other rules ten claims change their verdict at least once, and the notebook's section "The rule for
cutting blocks" shows which. How the paper formed values between 30 and 160 min and how it normalized its dynamic maps
are open too, and each is run under every plausible reading. The model gives a grid pattern when the direction of
movement drives it and there are four preferred directions, and not with the head direction the Methods name or with
the three preferred directions they print. The smoothing kernel, the LED that gives the position and the model's time
constant are assumed, and each is varied.
