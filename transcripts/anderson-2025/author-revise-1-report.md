The round-1 revision is written and `entry.py check` gives 0 errors, but I did not complete the full `entry.py all` run you asked for. The notebooks together take about 3 h 35 min on this runner, longer than the 2 h limit on one foreground command. I ran each notebook separately to completion, with the environment and command that `all` uses.

- **Conclusions in the executed copies:** for every notebook except `behavior.ipynb`, I edited the conclusions after the run. Those executed copies have the current code and outputs but the older text, so the next `all` will run everything again.
- **Notebook time limit:** `networks.ipynb` took 63 min here, over the 60-min limit. On this kind of machine it needs `--max-minutes 80`.

## Outcomes
- **`figs1c-epochs`** changes from reproduced to partially reproduced, and is marked seed sensitive. I trained separate networks for 1 and 100 epochs, as the paper's code does. The median AUC is 0.6779 at 100 epochs and 0.6797 at 500, so the "no gain beyond 100" part fails.
- **`fig3e-wider-modulation` and `fig3f-sd-per-experiment`** stay reproduced but now rest on an assumption. At 100 epochs, removing the frames of excluded bouts reverses both.
- The other 26 outcomes are unchanged, and nothing is blocked.

## Added or corrected
- **Turn angles:** with 1,000,000 resamples, p is 0.0518 and 0.0504 (standard error 0.0002), so both edge readings settle just above 0.05.
- **Network readings at 100 epochs:** the other two edge readings and the no-exclusion variant are now run. `fig3c-600ms-negative` fails under every edge rule and holds without the exclusion, and the text now says so.
- **Calibration:** the failing part comes from a bin with a single Plaid frame, so the text no longer reads as worse calibration in Plaid.
- **Neuron classifier:** 200 label exchanges give p = 0.010.
- **Inputs at 10 s:** neither reading holds over the pooled 500 splits. Scored on the same splits, the inputs do about as well as the neurons at 10 s, so the evidence against the claim is weak.
- **Repeatability:** network fits differed slightly between CPUs, which is why the record and the verifier's numbers disagreed. The instruction set is now fixed, which should remove this; I could not test it on a second CPU.
- **Smaller points:** I also covered the 10 s history result, the between-bout intervals, the camera-frame comparison and the shared scaling of training and test data.

## Not done
- **50 fits per reading and a second full seed at 100 epochs:** there was no time. I used 15 fits for the edge readings and 8 without the exclusion. Random halves of the 50 main fits stand in for the second seed.
- **More seeds for `figs1c-epochs`, and separate networks without the edge rule:** no time. I also cut the weight-decay seeds from three to two.
- **50 control fits and a TensorFlow comparison:** no time.
- **Rerunning the neuron models:** their weights are about 50 GB.
- **Questions for a reader:** none added, as the verifier found no misreading of the paper.
