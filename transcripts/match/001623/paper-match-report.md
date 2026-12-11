I've judged the one paper as **primary** for DANDI:001623. The verdict is written to `papers/match/001623.yaml`, and the validator ran with no errors and no output.

**doi:10.1016/j.cub.2025.10.018** ("Short-term memory by distributed neural network oscillators in a simple nervous system", Dunn et al., Current Biology 2025)
- **What decided it:** the dataset's archive description reads "Data accompanying publication 2025 Dunn et al curr biol". The paper's data statement says "All data reported in this paper is available at WormID.org", and the code is on the same WormID page as the paper.
- **The data match:** the dataset holds NeuroPAL whole-brain calcium imaging NWB files from 95 C. elegans subjects. That is the recording type behind the paper's main findings in Figures 2 to 5, which aggregate 50 and 39 worms.
- **Why the cheap checks didn't settle it:** they found two Zenodo records in the paper and treated them as other datasets. Both are software from the key resources table (NeuroPAL_ID and Eats-worm), not data.
- **What is uncertain:** Figure 1's behavior experiments on worms crawling freely on agar may not be in this dataset, since its name lists only whole-brain imaging. Claims based on those experiments may not be testable from it.
