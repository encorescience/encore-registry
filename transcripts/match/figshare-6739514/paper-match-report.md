`papers/match/figshare-6739514.yaml` now has a verdict for the one linked paper, and it validates. The status is `matched`, so the pipeline will go on to attempt this paper unless someone steps in.

**10.1038/s41598-017-12958-4 (Safari et al. 2017): `partial`, a borderline call**
- **Deciding evidence:** the archive description says the data "are the same as our recent publication (Safari et al., 2017)". It describes in vivo current-clamp recordings, in mV, from PV, SST and pyramidal cells.
- **Not testable:** the main findings on inhibitory currents (Figs 1 to 6) rest on voltage-clamp and slice recordings that the metadata do not describe. The paper offers its data only on request from the corresponding author.
- **Uncertain:** the visual response findings (Figs 7 and 8) might be testable. The metadata mention no visual stimuli, current injections or cell pairing, so possibly none of the paper's findings can be reproduced. I chose `partial` over `other_data` because the instructions say to when evidence is mixed.

**The archive does not link the dataset's own paper.** That is Ghaderi, Marateb and Safari 2018, "Electrophysiological Profiling of Neocortical Neural Subtypes: A Semi-Supervised Method Applied to in vivo Whole-Cell Patch-Clamp Data" (doi:10.3389/fnins.2018.00823). Its authors are the dataset's authors. It says "the recorded datasets are entirely available online at https://doi.org/10.6084/m9.figshare.6739514".

**Recommendation:** before an attempt runs, a person should add the 2018 paper to `papers/triage.yaml` as this dataset's paper. I did not change that file, since only the match file is kept. The match file's `reason` gives the 2018 DOI.

I did not open or download any data file. I read only the figshare metadata, the file names and the two papers. The 2018 paper's text, which I read to identify it, reports some results from these data; none of them are in the match file.
