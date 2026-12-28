I wrote one verdict to `papers/match/ebrains-axts-en0.yaml`, and the file passes validation.

- **doi:10.1038/s41467-018-06628-w**, "Lateral inhibition by Martinotti interneurons is facilitated by cholinergic inputs in human and mouse neocortex": **partial**.
  - **What decided it:** The paper's Methods say "we obtained tissue from the temporal lobe from five patients". The dataset holds recordings under exactly five human tissue codes (H114, H115, H116, H118, H119). The dataset is also titled "...in Human Neocortex" and describes recordings of up to 4 cells at once, which is the paper's human quadruple-patch experiment.
  - **What is missing:** The paper's mouse experiments are not in this dataset. Those are the optogenetic activation of cholinergic inputs in transgenic mice and the receptor pharmacology. The paper's only data statement says data are "available from the corresponding author on request", so no other dataset is named. I left `data_in` empty.
  - **For the attempt:** Only the human-cortex findings can be tested on this dataset.
