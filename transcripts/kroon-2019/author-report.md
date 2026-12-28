I tested 4 of the 27 claims, on the Allen Institute RNA-seq data the paper cites. The other 23 are blocked as `data_missing`. The entry passes `python tools/entry.py all` (notebook ran in 225 s, peak memory about 1 GB) and the handover is built in `executed/kroon-2019/handover/`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig4d-grm-in-pv | Reproduced. In layer 2/3 PVALB nuclei, GRM5 median is 1298 CPM against 0.45 for GRM1, and it is detected in 100% of nuclei against 52.6% |
| fig5c-grm-in-pyr | Reproduced. Of 3423 layer 2/3 excitatory nuclei, 99.0% have GRM1 and 100% have GRM5 |
| fig2h-grm-in-sst | Partially reproduced. Both genes are present in SST nuclei, but GRM5 in SST (837 CPM) is below PVALB (1298) and layer 1 PAX6/LAMP5 (990). Same under every reading |
| fig3g-grm-in-l1 | Not reproduced. GRM1 is detected in 72 to 73% of layer 1 interneuron nuclei, where the claim needs fewer than half. With a 10 CPM detection threshold (not the criterion's) it would hold |
| The other 23 claims (DHPG experiments, pyramidal cells, the connected pair, immunohistochemistry, and the two claims that depend on them) | Blocked, `data_missing` |

**2. The dataset**
- **What it holds:** EBRAINS H38T-5C2, pinned at v1, the only published version; the paper cites none. It holds one current-clamp step recording (24 to 80 s) for each of 15 layer 1 and 14 layer 2/3 interneurons, plus an overview spreadsheet and a data descriptor. There are no DHPG recordings, no voltage clamp, no pyramidal cells and no immunohistochemistry. The paper says the raw data are available from the authors on request.
- **Checks that passed:** no recording is deposited twice; units and ranges are consistent; the step command matches the recorded current where both are present; dates agree; patient count and sexes match the descriptor. Cell counts fit the paper's 15 layer 1 cells and 7 Martinotti plus 7 fast-spiking cells, though under standard cuts 8 cells, not 7, are fast-spiking-like.
- **Findings recorded:**
  - **Major:** none of the paper's DHPG experiments are in the dataset.
  - **Minor:** one overview row names a file that is not in the dataset (`_0000` where the deposited file is `_0003`), and its holding current (-60 pA) does not match the deposited file (about -3 pA).
  - **Minor:** the 16 patients match the paper's Table 1 by age and sex in 9 cases, 14 within a year, and 2 not at all. One matches only Table 1's occipital patient.
  - **Minor:** the descriptor's author contributions appear copied from another dataset.
  - **Minor:** the overview and descriptor give a high-chloride internal solution for every cell, which the paper used only for sIPSC recordings. The paper's current-clamp recordings, which include its Martinotti and fast-spiking cells, used K-gluconate.
- **Assumptions:** none; every reading gave the same outcome. I took the Allen release from the paper's citation: the human MTG release of 2018-06-14 (Hodge et al. 2018). CPM is exon plus intron reads, the release's own measure; recomputing it reproduces the release's genes-detected count in all 15,928 nuclei.
- **Question for the paper's authors** (a `methods_unavailable` finding): which Allen release, CPM normalisation and layers they used, and what measure supports "only rarely express GRM1".
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. Outside inputs must be pinned by "a DOI, or a repository at a commit". The Allen release has neither. I pinned it by its fixed download id plus the file's sha256, which the notebook checks.
2. pyabf only opens a file path, which conflicts with "do not download to disk". I passed each in-memory file to it through `os.memfd_create`. The archives doc could name this pattern.
3. The protocol says nothing about retrying archive errors. The EBRAINS data proxy returned intermittent HTTP 500s on both the listing and file reads, so I added bounded retries that raise after the last attempt.
4. Step 1.6 asks for a `methods_unavailable` finding only when an assumption is adopted or a claim is blocked. I added one anyway for open details that did not change any outcome. It is unclear whether that is wanted.
5. The protocol does not say whether claims blocked as `data_missing` need a notebook section. I gave them none and explained them in the header table and the record.

**4. Runtime and failures**
The run took about 30 minutes (16:50 to 17:20 UTC). Nothing failed in the final run. The only problems were the transient proxy 500s, handled by the retries. One draft duplicate check correlated raw first sweeps, which looked identical across cells because the step shape dominates; I replaced it with a correlation of the baseline noise (highest 0.03). Some untracked dotfiles and folders in the repo root (`.bashrc`, `.mcp.json`, `scripts`, …) are sandbox `/dev/null` mounts created before the run; I left them alone, and the workflow should not commit them.

Files are in `entries/kroon-2019`:
- `reproduce_kroon_2019.ipynb`
- `kroon2019.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/kroon-2019-01.yaml`.
