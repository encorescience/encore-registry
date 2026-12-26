**doi:10.7554/elife.106270: `other_data`**

- **Deciding evidence:** the paper's Data availability section cites a different deposit, figshare 10.6084/m9.figshare.28326998. That deposit's page describes it as the data accompanying this paper, with imaging and kinematics from 5 mice.
- **What this dataset holds:** its description says it accompanies a sister paper from the same group (Salimian, Grier and Kaufman), with 98 sessions from 6 mice. That paper is "Neural activity profiles reveal overlapping, intermingled subpopulations spanning area borders in mouse sensorimotor cortex", doi:10.7554/eLife.109240. It used a 15-target task, while the linked paper used two water spouts.
- **Source of the wrong link:** the archive description links to 10.7554/eLife.109240.1 but displays the text "10.7554/eLife.106270.1". The registry has the displayed DOI.

No linked paper is `primary` or `partial`, so the dataset will be held for a person to review. The linked paper's data are in Figshare:28326998, recorded in `data_in`.

**Suggested fix:** correct the paper in `papers/triage.yaml` to 10.7554/eLife.109240 and rerun the match. Crossref lists this dataset as that paper's supplement, so it is very likely the primary paper. I did not read its full text or change the triage file.

**Verdict choice:** `wrong_doi` was the close alternative, since the displayed DOI is a slip. I chose `other_data` because the linked paper is related work and names its own data. Both verdicts lead to the same hold.

The match file passes validation. I opened no data files.
