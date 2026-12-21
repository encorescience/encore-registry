The one paper is `primary`. I wrote the verdict to `papers/match/dryad-44j0zpchc.yaml`, and the validator passes.

**doi:10.7554/elife.81978**, "Gasotransmitter modulation of hypoglossal motoneuron activity": `primary` (`by: agent`).
- **Deciding evidence:** the paper's Data availability section cites this dataset by its title: "Garcia AJ, Browe B. 2022. Numerical Data from: Gasotransmitter Modulation of Hypoglossal Motoneuron Activity. Dryad Digital Repository." It gives no DOI, which is why the script's check found no mention of this dataset.
- **Supporting evidence:** the dataset's file names match the paper's figure panels and tables, for example `Figure_2D_IO_Ratio_HO2ko.xlsx` and `Table1.networkpreBotCXIInproperties.xlsx`.
- **Limit for an attempt:** the dataset holds only the numbers behind each figure (Excel files), not the raw slice recordings. An attempt can recheck the paper's statistics and plotted values, but it cannot redo the analysis from the recordings. I put this in `reason`.
