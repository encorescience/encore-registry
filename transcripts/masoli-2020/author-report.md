I did Author steps 1 to 5 and ran `handover` (step 6). `tools/entry.py check` reports 0 errors, and `all` passed from a clean environment in 820 s. I did not verify my own work and committed nothing. The handover is in `executed/masoli-2020/handover/`, the record in `attempts/masoli-2020-01.yaml`, and the entry in `entries/masoli-2020/`.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| passive-properties | not reproduced (Cm 3.17 pF is within tolerance; Rm 1.55 GOhm, Rs 43.5 MOhm and f VC 1.87 kHz are not) |
| fig1-subtype-proportions | not reproduced (17.9/64.3/17.9%; the required ordering fails) |
| fig1-early-stable-late-diverse | not reproduced (only 9 of 26 cells stay within 22% over the first 500 ms) |
| fig1c-finitial-linear | reproduced, `assumed: true` (holds with a -20 mV spike threshold, fails at 0 mV) |
| fig1d-accelerating-ifc-peak | reproduced |
| fig3a-kmeans-three-clusters | partially reproduced (k = 3 has to be imposed) |
| fig3a-accelerating-own-cluster | not reproduced |
| fig3b-ifc-by-subtype | reproduced |
| fig6b-models-late-adaptation | not reproduced (the mild adapting model's IFC is below the strong adapting one's) |
| fig7b-potassium-current-adaptation | not reproduced (the K+ difference is 0.6 to 2 pA, not 8; the 7.1 mV upstroke part holds) |
| fig2 ×2, fig3c/d/e, epsc-amplitude, ppr, fig8b, fig4 ×4, fig5 | blocked, `data_missing` |
| fig7a-cav22-ifc-correlation | blocked, `other` (the 150 models are not deposited) |
| fig8cd-model-sfc-sn | blocked, `not_runnable` (the published models contain no synapse) |

**2. Dataset, assumptions and questions**
- **Partial deposit.** v1 is the only version, so it is the one pinned. It holds 29 step-protocol cells of the paper's 63 and 20 IV cells. The 15 "EPSP" files are 5 pulses at 50 Hz, not the paper's mossy fiber trains. There are no voltage-clamp EPSC trains, no TRPM4 recordings and no images. Both gaps are recorded as `major`.
- **Live paper examples.** Three of the four example recordings are byte-identical (same MD5) to dataset files; 18gen16_0005 is 180116_0005. The mild adapting example 101018_0012 is missing from the dataset; I read it from the live paper's bucket as an input.
- **Channel labels.** The second channel of the step files is labelled pA but is the membrane potential plus an offset of about -60. The injected current exists only in the protocol's epoch table (`minor`).
- **Descriptor.** It gives 30 °C and p18 to p25; the paper says 32 °C and 18 to 24 days (`minor`).
- **Assumption: spike threshold.** The claims file's 0 mV threshold misses real spikes that peak between -20 and 0 mV. It changes the counts in 129 of 481 sweeps, including 6 cells at 10 pA. I adopted -20 mV and show every result at 0 mV too. Only fig1c's outcome depends on this choice.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings):
  - How were spikes detected?
  - How were Cm, Rm and Rs derived from the fit? 14 of the 20 IV files are sampled at 20 kHz, too slow to resolve the fast transient.
  - Which k-means settings were used (feature scaling, silhouette distance, the k range), and what rule set the accelerating cells aside?
- **Models.** The four models are public under new catalog ids; the ids the claims file gives return 404. Their calcium buffer file `cdp5_CR.mod` does not compile under NEURON 9, so I used NEURON 8.2.7.
- **Questions to a reader:** none.

**3. Where the protocol was unclear or did not fit**
1. A claim marked `data: elsewhere` whose data are public nowhere (fig7a) cannot be blocked as `data_missing`, because the checker rejects it. I used `other` and explained why.
2. A standard choice that the claims file says "should not change the outcome" (the 0 mV threshold) did change it. The protocol does not say whether that needs a reader. I treated it as an open method detail under step 1.6: ran both readings, adopted one as an assumption, and recorded a question for the authors.
3. Inputs must be pinned by a DOI or a repository commit. The model zips and the live-paper trace sit in an unversioned EBRAINS bucket, so I pinned them by MD5, checked in the notebook.
4. "Do not write files to disk" conflicts with compiling NEURON models, which need their files on disk. I unpacked and compiled them in a temporary directory and recorded this as a deviation.
5. The protocol does not say how to judge a criterion that says "the reading that reproduced" a claim when no reading did (fig3a-accelerating-own-cluster). I ran every reading.

**4. Runtime and failures**
- The run took about 2 h 25 min (08:54 to 11:18 UTC). The notebook takes 14 min: about 4 to stream the files and about 9 to simulate the models.
- The data proxy failed some requests at random; the loader now retries.
- `nrnivmodl` was not on PATH in the clean environment; this is fixed.
- An empty `.claude/` folder appeared in `entries/masoli-2020/`, presumably made by the agent tool. Removing it needed approval, which this session cannot give, so it remains. It holds no files, so git will not track it.
