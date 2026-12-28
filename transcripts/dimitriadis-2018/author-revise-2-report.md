The round 2 revision is finished. No outcome changed and none is proposed, so a third verification round has nothing to review. The clean run passed all three notebooks, and `entry.py check` gives 0 errors.

## Outcomes
The verifier agreed with all 27: 18 reproduced, 3 partially reproduced, 2 not reproduced and 4 blocked. No finding is rated critical, and there are no questions for a reader.

## The main correction: `fig7b-example-peaks`
- **Cause:** the notes and conclusion were not wrong for the run they came from. The spike sorting gives slightly different units on different machines, and the verifier read a copy made on another one.
- **Numbers:** this run matches two of the four panels in the main reading, as the record said. The verifier's copy matched three. Both counts are partial under the criterion.
- **Text:** the conclusion, summary, notes and README now say that the count depends on the machine and that the evidence is weak.

## Other corrections
- **`fig7b-adjacent-electrodes`:** the notes give both sets of counts. They also say that holding the instruction set at AVX2 does not remove the differences between machines.
- **Four acute claims:** the "no executed copy" text is gone. The notebook ran in full, with the same noise values as before.
- **Smaller points:**
  - the exception in Animal 3's poke timing
  - 1164 against 1147 units on day 10
  - 205 against 206 pokes
  - 296 electrodes kept in Animal 3
  - the wording on the low-frequency (LFP) channels
  - how far down the EBRAINS listing goes
  - the figshare, DataCite and Zenodo searches, which are not shown in the notebooks

## Added outputs
- **Figure 7B:** counts per region, the panels matched under each clustering seed, and the cortical units near 115 uV.
- **Spike spread:** the noise reading repeated on only the units whose average waveform and template peak in the same place. The result is the same, including in Animal 1, where the verifier found that reading less secure.

## Not done, or worth knowing
- **Run time:** the survey notebook took 72 minutes, over the protocol's 60. My first clean run failed because its sorting cell passed the default limit of 3600 s. The run that passed used `--timeout 7200 --max-minutes 120`, the limits in the repository's check workflow. The README explains this.
- **Finish time:** that run ended at 04:45, after the 04:20 stop for analysis. No analysis was added after 04:20, only the record and the checks.
- **Still open, as the verifier noted:** Kilosort 1 was not compared with Kilosort4 because it needs MATLAB and a GPU. The t-SNE was not run again, and the authors' manual labels are taken as deposited.
- **Not mine:** four files under `tools/` were already modified when I started, and I left them alone.
