**doi:10.1017/s0954579425100643 (Lindenmuth et al., maltreatment and cognitive control connectivity): `partial`**

- **Deciding evidence:** the paper says "The dataset used for the final analyses will be deposited in OpenNeuro", and ds007584 is that deposit. Its archive metadata cites this DOI and lists Lindenmuth, Casas and Kim-Spoon among its authors. Both have 167 participants, and the file names (`ses-w1w2`, `ses-w5w6`) match the paper's Time 1/2 and Time 5/6 connectivity composites.
- **Why not `primary`:** the dataset holds small per-participant ROI tables and no raw MRI. `participants.tsv` is about 37 bytes per person, which looks too small for the maltreatment, depression and substance use scores. The paper's main mediation findings need those scores, so probably only the connectivity findings can be tested.
- **What is uncertain:** I inferred the missing scores from file sizes and opened no data file. If the scores are there, the verdict should be `primary`.

The paper names no other dataset, so I left out `data_in`. The match file passes validation, and I did not commit or push anything.
