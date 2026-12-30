**doi:10.3389/fpsyg.2026.1879495: `primary`**

- **Deciding evidence:** the paper's Data availability statement says "the analysis was conducted using an openly available dataset from OpenNeuro (OpenNeuro Dataset ds007172)", and adds that the authors' own group produced and uploaded it.
- **Metadata agrees:** both the paper and the dataset's README describe 100 participants. The three tasks the paper analyses (words, faces, emotional faces) are among the dataset's tasks. The paper's 98 participants (53 females, 45 males) fit the README's 53 females, 46 males and 1 diverse individual after its two exclusions.
- **The other dataset it names, OSF g74vq:** the paper describes this as the preprocessed version of the same data plus the handedness data, so I did not lower the verdict to `partial`.

**For the claims and the attempt:**
- The authors ran their analysis from the preprocessed OSF files, so an attempt from ds007172 has to redo the preprocessing from the raw EEG.
- The paper points to OSF for handedness. I did not open `participants.tsv`, so I don't know whether the handedness scores are also in ds007172. The handedness findings depend on them.

The dataset's README cites an earlier paper by the same group as its description, Reinke, Deneke & Ocklenburg in *Laterality* (doi:10.1080/1357650X.2025.2591660). It is not among the papers listed for this run, so I gave it no verdict. A person may want to add it in triage.

The match file passes validation, and I have not committed anything.
