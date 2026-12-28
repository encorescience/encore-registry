**doi:10.1098/rsos.191640, "Swimming exercise enhances brain plasticity in fish": `partial`** (`by: agent`)

- **Deciding evidence:** the paper lists a supplement called "Data file used for statistical analysis". The dataset is that file: its archive checksum matches the paper's supplementary xlsx. The title and authors match too.
- **Should be testable:** growth (body mass and specific growth rate), and qPCR expression of *syt*, *bdnf*, *pcna* and *neurod* in the Dl, Dm and Vv.
- **Why not `primary`:** the RNA-seq findings (1772 differentially expressed transcripts and the GO categories) rest on read counts for 48,436 genes. I infer that a single 38 KB Excel file is too small to hold them. I found no repository named for them in the paper, so there is no `data_in`.
- **Uncertain:** the metadata do not list the file's variables, and I did not open it. Which growth and qPCR measures it holds is therefore unconfirmed.

The match file passes validation (exit 0).

**Fix before the claims step:** the dataset's contents appear to be exposed in `paper/`, where the claims reader could see them.
- `paper/10.1098-rsos.191640.supp-rsos191640supp2.xlsx` is byte-identical to the dataset file (same md5).
- `paper/10.1098-rsos.191640.txt` has a section for that supplement starting at line 10659, which probably holds its extracted contents. I saw only the heading, not what follows.

Both should be withheld from the claims reader. I left them unchanged, since only the match file is kept from this run.
