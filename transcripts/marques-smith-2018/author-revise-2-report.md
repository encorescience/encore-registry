No outcome changed. All 25 stay as the verifier agreed in round 2, and nothing is under `proposed`. The final `python tools/entry.py all entries/marques-smith-2018` passed both notebooks (main 46.7 min, inclusion 41.5 min), and `check` reports 0 errors. Apart from the new cells and the run times, the outputs are identical to the previous run's.

**What I corrected, point by point:**
- **Finding 1 (the offset in `cXX_extracellular_spikes.npy`):** the verifier is right. A new data-check cell shows the file equals the patch spike time plus the lag of the averaged waveform's trough on the highest channel, in all 21 cells. That is what the descriptor's file listing says the file holds. I kept the finding at `minor` but recast it as the descriptor describing the file in two different ways, as the verifier suggested. The README and the Summary no longer call the offset undocumented, and they give the lag range as -15 to 14 samples.
- **Finding 5:** it no longer cites an earlier run that has no output. A new cell shows the paper's feature function failing on a synthetic trough three samples wide and running on one eight samples wide.
- **interneurons-5-of-21:** the conclusion and notes now say "closest from above on half-width". They also list the six pyramidal cells with shorter half-widths (c26, c28, c37, c44, c45, c46), which only trough-to-peak separates from the interneurons.
- **fig6c-amplitude-decline:** the variants sentence now says the other four features reach at most 7 of one sign (p = 0.180), below the 8 the criterion needs.
- **README:** sync residuals now say within 3.2 samples. Run times now say 45 to 52 and 40 to 45 minutes; `entry.yaml` has 52 and 45.
- **The unstated 100 Hz deviation:** it is now recorded on every outcome that uses the averaged waveforms, spike features or detection ratios. The helper now keeps the detected probe spikes and the 100 Hz spike times, and a new cell recomputes the fig5 detection ratios with the Methods' 100 Hz patch spikes. Both fig5 outcomes stay the same:
  - fig5-detection-nine-cells: still 10 cells under reading (a) and 9 under reading (b), the same cells, with c37 at 0.957 and 0.952.
  - fig5-below-threshold-undetected: the same three exceptions (c19, c21, c27), and c22 stays at 0.123.

**Added:**
- **Reader question:** a new entry in `questions/marques-smith-2018.yaml` on predicted-channel-accuracy. The criterion says the targeted depth is in `Data_Summary.xlsx`, and it is not. The claim itself is unchanged.
- **Round 2 in the record:** recorded under `verifications` with the verifier's reasons and my responses. Its `findings` list has finding 1 (`agrees: false`, with the verifier's proposal to withdraw or recast). No finding is rated `critical`.

**Not done, and why:**
- **Averaged waveforms with 100 Hz spikes:** they are not recomputed, because that needs the data streamed again. The 100 Hz variant covers only the detection ratios, and the deviation says so.
- **Open points:** round-1 points 3 and 12 (sessions-classified, distance-major-factor) still wait on the reader's answers. c21's one-sample margin (point 10) is stated in the notes, but the conclusion is unchanged.

Nothing is committed. The edits to `tools/build_site.py` and `tools/site_assets/app.css` were already in the working tree when I started, and I left them alone.
