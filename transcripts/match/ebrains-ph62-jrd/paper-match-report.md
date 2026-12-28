I judged the one paper the archive names as **partial**, and wrote that verdict into `papers/match/ebrains-ph62-jrd.yaml`. The file passes validation.

**doi:10.1016/j.crmeth.2022.100221** ("All-viral tracing of monosynaptic inputs…"):
- **What decided it:** the paper's data statement says "Electrophysiology data used in this manuscript have been deposited online (The DANDI Archive…" with the DOI for DANDI 000230. This EBRAINS dataset's file list is those same DANDI 000230 files: two mice (sub-58313, sub-70375), with open field and laser stimulation sessions recorded by tetrodes in the medial entorhinal cortex.
- **What can be tested:** the findings from the optogenetic tagging recordings (Figure 5C and Figures S3 and S4).
- **Why only partial:** the paper's main results do not rest on this dataset. These are the success rates for targeting single starter cells, the rabies tracing histology and the two-photon calcium imaging. The paper does not deposit those data anywhere, so I left `data_in` empty.
