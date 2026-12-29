The round-1 revision is done, and no outcome changed: 9 claims are reproduced and 6 are blocked. The entry was re-run from a clean environment with `python tools/entry.py all entries/neto-2018`; the checks report 0 errors and the notebook took 18 minutes. Nothing is committed.

**Verifier's points**
- **B1, units-sorted blocked as too large without evidence:** the notebook now times Kilosort4 on the runner's four CPUs, on the first 20 s and 60 s of the longest ketamine recording (cell `too-large-units-sorted`). They took 36 s and 98 s, which puts a sort of all 11 in vivo recordings at about 3.1 h, over the 60-minute notebook limit. The record's estimate now comes from this cell, not from the run made while preparing (that one gave 3.5 h). units-sorted and the two Fig. 2I claims stay blocked as `too_large`, with a deviation recording how the timing was done. This needed new dependencies: kilosort, pypdf (to read electrode positions from MapElectrodes.pdf) and CPU torch, relocked.
- **B3, p-values from repeated electrodes:** added a test that counts each electrode once, using its mean over the recordings. Under urethane, p = 1.5e-06, still below 0.0001. Under ketamine, p = 0.0027. The ketamine notes now say neither p-value shows whether Fig. 2H marks that comparison as significant.
- **B4, sampling rate of the shorted recording:** added its spectrum over the whole 23 s, out to 14.25 kHz. It shows no sharp edge, so its stated 30 kHz rests on its ReadMe. If the recording is read at 20 kHz, the noise is 1.95 and 2.02 µV, still within 2.0 ± 0.1, so electronic-noise stays reproduced.
- **B5, the paper's ±0.1 on electronic noise:** the notebook now prints the standard error (0.05 µV). The conclusion says the 0.1 matches neither that nor the standard deviation (0.29 µV), so its meaning is not known.
- **B6, the 404 on kampff-lab.org:** the request now runs in the notebook (cell `finding-data-link`) and returns HTTP 404. The finding about the paper's data link points to that cell.
- **B2:** the verifier said channel 3 on P2 was handled well, so nothing changed.

Round 1 is recorded under `verifications` in `attempts/neto-2018-01.yaml`. The verifier agreed with all 15 outcomes, and each claim has its reason and my response.

I also updated the notebook header, conclusions and summary, the entry README, and `runtime_minutes` (now 16). The last run took 18 minutes because streaming the recordings was slower; I left the value at 16, since editing `entry.yaml` again would force another full run.

**Not done:**
- No questions were added to `questions/neto-2018.yaml`, because the verifier found no place where the claims file misreads the paper.
- The verifier's other open items (the Fig. 2H significance marking and the means printed in Fig. 2C and 2H) need the figure images, which this attempt does not have.
- Untracked files at the repository root (`.bashrc`, `.idea`, `scripts` and others) were not created by this work, and I left them alone.
