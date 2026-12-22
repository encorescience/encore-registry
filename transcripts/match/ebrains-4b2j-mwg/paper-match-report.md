**doi:10.1523/jneurosci.1985-18.2019 (Soda et al., 2019): `partial`**

- **Deciding evidence:** the archive description says the dataset holds voltage-sensitive dye recordings of the granular layer "in acute slices of the cerebellar vermis (as in Soda et al., 2019)". This matches the technique, tissue and stimulated pathway of the paper's imaging experiments (Figs. 3, 4 and 9). The dataset's creator, L. Mapelli, is co-first author of the paper, and its contact person, E. D'Angelo, is co-last author.
- **Why not `primary`:** the dataset lists only 13 imaging files from four subjects. The paper's granule cell patch-clamp recordings, which carry many of its findings, are not in it. The paper names no dataset or other data location, so I left out `data_in`.

**What is uncertain** (also in `reason`, apart from the last sentence of the second point):
- The metadata I read give no genotype or drug conditions. The wild-type versus IB2 KO comparison may therefore not be testable.
- The dataset describes single-pulse stimulation, while the paper's excitation and inhibition maps used medium frequency stimulation. These may not be the paper's own recordings. If they are not, or if the files hold only wild-type control slices, few of the paper's findings can be tested.

**What I could not read:** the EBRAINS dataset page and its API did not respond, so I used the entry in `targets/ebrains.json` and the DataCite record. I opened no data files. I also left the dataset's descriptor PDF (`HBP_DataDescriptor_VSD.pdf`) unopened, because it sits among the dataset's files. It may state the genotype and conditions, so a person could check it before an attempt is run.

`papers/match/ebrains-4b2j-mwg.yaml` passes validation, and I have not committed anything.
