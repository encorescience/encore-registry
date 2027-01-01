# Kobayashi et al. (2022) on OpenNeuro ds004128

A reproduction attempt of Kobayashi, Kable, Hsu and Jenkins (2022), "Neural representations of others'
traits predict social decisions" ([doi:10.1073/pnas.2116944119](https://doi.org/10.1073/pnas.2116944119)),
on [ds004128](https://openneuro.org/datasets/ds004128/versions/1.0.0), snapshot 1.0.0.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

- `behavior.ipynb`: how the recipients' warmth and competence relate to the choices (17 claims).
- `fmri_rsa.ipynb`: the searchlight representational similarity analysis, recomputed from the raw BOLD
  runs, and its relation to each participant's choices (8 claims).
- `dictator.py`: reading the snapshot and the OSF files, the choices, and the permutation test.
- `rsa.py`: realignment, GLM, cross-validated distances, normalisation, group test.

The outcome of every claim is in the summary at the end of each notebook and in
`attempts/kobayashi-2022-01.yaml`.

## What to know before reading the results

- No T1 image of the snapshot can be read: the archive lists 32 and answers "no such version" for each.
  Gray matter and the normalisation therefore come from the mean EPI and a template.
- SPM12 and FSL are replaced by Python code written for this entry.
- The paper leaves the definition of gray matter and the residuals behind the covariance open. The
  reading adopted for the trait claims of presence is the one whose maps agree best with the 32 maps the
  authors deposited on OSF ([qkrhm](https://osf.io/qkrhm)). The claims on individual choices are judged on
  the claims file's main reading. The other readings are shown beside each.
- The paper does not define the group mask either. The two partial outcomes depend on it: see the
  conclusions of `fig2b-mentalizing-trait` and `fig2b-frontal-trait`.
- The deposited maps show the orbitofrontal cluster in the group test used here, and the maps made from
  the raw data do not. The two orbitofrontal claims fail in this substitute pipeline; that is not
  evidence against the paper.
- The masks of the choice analysis come from the deposited maps, as the raw data give no cluster in the
  orbitofrontal cortex.

## Checks made

- The events files against the authors' choice logs, trial by trial.
- The printed correlations against the ones computed here, with each of two rules for repeated pairs.
- The side of the button press in the images, and its timing against the events, and the trait analysis
  with the events moved by -2 s.
- What the signal mask removes around the orbitofrontal peak, and the analysis without it.
- How many of each participant's voxels lie in the regions of the two claims of absence.
- How far the choice result in the orbitofrontal cortex rests on one participant.
- The group test without the three participants over the paper's motion limit.
- Each participant's map against the one the authors deposited, and against another participant's.
- The same group test on the deposited maps, which separates the group stage from the steps before it.

## Running it

`python tools/entry.py all entries/kobayashi-2022`, about one hour, with up to four processes of about
4 GB at their peak. Nothing is written to disk.
