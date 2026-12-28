I judged the one linked paper as `primary`, and the match file passes validation.

- **doi:10.1038/s41598-021-83209-w**, "Stellate cell computational modeling predicts signal filtering in the molecular layer circuit of cerebellum": **primary**. The deciding evidence is the paper's Data availability section, which says: "The experimental traces can be found on the HBP knowledge Graph at this link: https://kg.ebrains.eu/search/instances/Dataset/3ca4af33-64bd-437a-9c53-2dac19e10168". That ID is this dataset's Knowledge Graph ID. The paper's Methods also fit the dataset description: whole-cell patch-clamp recordings from cerebellar stellate cells in mouse slices, with parallel fiber stimulation.

The script's `names_this: false` came from the paper naming the dataset by that ID, not by its DOI 10.25493/M1AQ-3AC. I left the `checks` block as the script wrote it.
