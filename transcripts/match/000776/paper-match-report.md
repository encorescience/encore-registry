I judged the one paper the archive links to DANDI:000776 as **`partial`**. `papers/match/000776.yaml` is written and passes validation.

**doi:10.1016/j.cell.2023.07.035**, "Brain-wide representations of behavior spanning multiple timescales and states in C. elegans"

- **Deciding evidence:** the archive describes itself as a "Dataset of 38 worms from" this paper, by title. All 38 subject names carry SWF702, the paper's NeuroPAL strain.
- **What can be tested:** findings on identified neuron classes, which rest on the paper's 40 NeuroPAL/GCaMP7f animals.
- **What is missing:** going by the subject names, the recordings from the strain without NeuroPAL (SWF415), including the first 14 animals, are not there. The GFP controls and the behavioral assays are not there either.
- **Where the rest is:** the paper gives Zenodo:8150515 and www.wormwideweb.org for its data. I listed the Zenodo record in `data_in`; the website is named in `reason`. The paper's other Zenodo record, 8151918, is code, so I left it out.

**Uncertain:** the paper does not name this dataset. Nothing I read explains why the archive has 38 NeuroPAL animals where the paper reports 40, or which two are missing.

I opened no data files, only the archive metadata and the file listing.
