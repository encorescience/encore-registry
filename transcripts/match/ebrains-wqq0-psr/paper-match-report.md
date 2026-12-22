The one paper the archive names is `primary`. I wrote the verdict to `papers/match/ebrains-wqq0-psr.yaml` and it passes validation.

**doi:10.1073/pnas.1814504116**, "Columnar clusters in the human motion complex reflect consciously perceived motion axis": **primary** (`by: agent`).
- **Deciding evidence:** The paper's Data deposition section says the data are "structural and functional MRI images for the five analyzed participants", deposited at Zenodo 10.5281/zenodo.1489227. This EBRAINS dataset is a copy of that deposit:
  - Its data descriptor link points to Zenodo 1489228, which is probably the umbrella DOI for all versions of 1489227.
  - Its title is the paper's title.
  - Its file list holds exactly the five analysed subjects (sub-01, 03, 07, 08, 09). Each has the ambiguous-motion, unambiguous-motion and motion-localizer runs that the main findings rest on.
- **What the dataset lacks:** The extra third and fourth scanning sessions behind the paper's control experiments, which are in its SI appendix, are not in the file list. The main results do not depend on them.
- **The script's check:** It flagged that the paper names other Zenodo records (1401465 and 1401468), and that is why it left this paper undecided. Those two are software references in the citations, not data. 1401468 is a visualization tool; 1401465 is cited only by its DOI in the text I have.
