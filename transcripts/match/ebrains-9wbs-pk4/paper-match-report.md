The paper doi:10.3389/fpsyt.2019.00513 (Frontiers in Psychiatry 2019, on NLG3 knock-out mice) is **`partial`** for EBRAINS:9WBS-PK4. The match file passes validation.

**What decided it:** the dataset's files are only the three-chamber test videos. Its folders are "Sociability Data, trial 1 and 2" and "Social Novelty data, trial 3", each split into control and NLG3 KO mice, and the archive lists video tracking as the only technique. That matches the paper's three-chamber Methods. So only the paper's sociability and social-novelty findings can be tested on this dataset.

**What the dataset doesn't hold:** most of the paper's findings rest on other data:
- in vivo recordings (LFP and juxtacellular single units) in CA2 and CA3 of anesthetized mice
- whole-cell patch clamp in hippocampal slices
- western blots, immunohistochemistry and the open field test

The paper names no deposited dataset. Its data statement says "All datasets generated for this study are included in the manuscript and the supplementary files."

**Where the rest may be:** I set `data_in` to EBRAINS:by0j-9p9 ("Trans-synaptic signaling and rhythmogenesis in the hippocampus"). It names the same paper and lists juxtacellular electrophysiology and stereotactic surgery, so it probably holds the in vivo recordings. I inferred that from its metadata only and did not open its files.

The relation `IsDocumentedBy` and the `checks` block are unchanged, and I did not set `confirmed`. Nothing was committed.
