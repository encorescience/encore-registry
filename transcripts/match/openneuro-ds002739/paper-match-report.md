**doi:10.7554/elife.38293, "Human VMPFC encodes early signatures of confidence in perceptual decisions": `primary`**

- **Deciding evidence:** the paper names OpenNeuro ds001512 as its full EEG-fMRI dataset. The OpenNeuro page for ds002739 says "This dataset was previously accessible at ds001512. The dataset was reuploaded due to privacy considerations." OpenNeuro now reports that ds001512 does not exist, so ds002739 is the current copy.
- **Supporting evidence:** both have 24 subjects, two runs each, and the same task of judging motion direction and rating confidence. The dataset title and its authors (Gherman and Philiastides) match the paper's own data citation.

The paper also points to a Dryad deposit (10.5061/dryad.3dn0045) with the data and code for its figures. I left it out of `data_in` because the full recordings are in ds002739.

The verdict is in `papers/match/openneuro-ds002739.yaml`, which passes validation. I did not open or download any data files, and nothing is committed.
