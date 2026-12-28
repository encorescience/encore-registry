The paper is **`partial`**, so the dataset has a usable paper. The match file `papers/match/physionet-sgamp.yaml` passes validation.

**doi:10.1371/journal.pcbi.1002089**, "Optimal Stimulus Shapes for Neuronal Excitation" (Forger, Paydarfar, Clay 2011)

- **Deciding evidence:** the PhysioNet page lists this paper by name under "The data set is also used in". The preparation and stimuli agree too: both describe squid giant axons driven by "stochastically summated polysynaptic currents (PSCs)" and by current pulses.
- **Why not `primary`:**
  - PhysioNet names a different paper as the original publication: Paydarfar, Forger and Clay 2006, J Neurophysiol 96:3338-3348.
  - The paper reports seven axon preparations and the dataset holds 8 axons. Neither source says which axons correspond, or whether every experiment is included.
  - The paper's calculus of variations results come from the Hodgkin and Huxley model, not from recordings.

**For the claims reader:**
- **The 100-second trial:** the paper's Figure 3 uses a 100-second stimulation trial, while its Methods give 10-second periods. Most raw files appear to be about 12.5 seconds long and the longest about 39 seconds. I estimated this from listed file sizes, assuming two 16-bit channels at 125 kHz. That trial may therefore be missing or split across files. This point is not in the match file.
- **The 2006 paper:** its DOI is 10.1152/jn.00486.2006, and it is not among the papers the registry lists for this dataset. It may be the better primary paper, so a person could consider adding it in `papers/triage.yaml`. I could only read its abstract, because the publisher's page did not return the full text.

I opened no data files.
