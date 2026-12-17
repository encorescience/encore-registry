I ran steps 1 to 6 of the Author protocol and the handover is built. Four of the 23 claims could be tested, all four resting on a stated assumption; the other 19 are blocked. The final notebook run passed `entry.py all` (18.9 min, peak 7.1 GB), and its outputs match the earlier runs number for number. Nothing is committed.

The EBRAINS files could not be read: the data proxy lists all 141 files but returns HTTP 403 for every one ("underlying bucket is not public"). I read the paper's own Zenodo deposit instead (ZENODO:1489228, version 1.0.1, the newest), which EBRAINS names as its source. It holds the same files with the same names and byte sizes; only two small JSON files of sub-01 are EBRAINS-only. The registry should list the paper on ZENODO:1489228.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| hmt-localizer-bilateral | reproduced (assumed): FDR thresholds within 10% in 5 of 5 subjects under both FDR sets; clusters in both hemispheres at least 30 mm from the midline |
| physical-clusters | partially reproduced (assumed): clusters in every subject, but thresholds within tolerance in at most 3 of 5 (S3 and S9 always outside) |
| fig2b-physical-similar-pattern | reproduced (assumed): expected signs in all 5 subjects under 37 of 48 readings, 4 of 5 under the other 11 |
| tables2-physical-modulation | partially reproduced (assumed): signs match (all 20 under many readings), but at most 4 of 20 values within the paper's standard errors |
| 11 claims on ambiguous motion and behaviour | blocked, `data_missing` (no button presses) |
| 5 claims on control experiments I to III | blocked, `data_missing` (not deposited) |
| fig4d-columnarity-physical, figs10-directional-autocorrelation, tables3-cortical-thickness | blocked, `not_runnable` (BrainVoyager segmentation and grid sampling; the hand-polished segmentation and ROI are also not deposited) |

**(2) Dataset, assumptions and questions**

Findings about the data:
- **No events, behaviour or sidecar files.** The button presses that define the main (ambiguous motion) result are missing, although the paper's code repository says the deposit carries `*.tsv` stimulus files.
- **Not deposited:**
  - the session-1 localizer run;
  - control experiments I to III;
  - the hand-drawn hMT+ ROI and the polished segmentation.
- **Condition timing.** It had to be rebuilt from the stimulus code (commit 68aa2c40). Which of the four condition files each localizer run used is not recorded; fitting each to the data identifies them clearly (R² 0.29 to 0.47 against at most 0.09).
- **Volume counts.** sub-01's four session-1 slab runs have 301 volumes where 300 are stated; sub-07's session-1 phase1 field map has 6 volumes where 5 are stated.
- **Paper against its code.** The SI describes physical motion in 40 s blocks; the stimulus code builds 80 s blocks, which match the stated 300 volumes. The 40 s design finds no significant voxels in any subject; the code's design finds clusters in all of them.
- **No duplicates.** Acquisition times in the headers are all distinct, so no run was deposited twice.

Assumptions:
- **ROI.** The localizer-significant voxels at least 25, 30 or 35 mm from the midline, in place of the hand-drawn grey-matter ROI. Without that restriction the selection includes a large early visual cortex cluster at the midline.
- **Preprocessing is simpler than the paper's.** One translation per volume and a rigid alignment of each run, with no slice-time or distortion correction.
- **Periods.** Taken from the stimulus axis changes, since there are no button presses.

Weak alignment: S3's session-1 runs align to the reference with r = 0.57 to 0.60 only (others 0.80 to 0.92), which may explain its weak results.

Questions for the paper's authors (recorded as a `methods_unavailable` finding): can the ROI masks or the segmentation be deposited, and which eight parameters give the reported dof of 1492 and 1792? I asked a reader nothing.

**(3) Protocol issues**
1. The protocol has no case for a target whose files are unreadable while an identical copy exists elsewhere. Step 1.4 says to list such a copy under `inputs`, but the site build crashed (IndexError in `page_dandiset`) unless the attempt's `datasets` included EBRAINS. I listed both datasets and also put Zenodo under `inputs`.
2. When the dataset has no events, the design timing has to come from the paper's code. The claims' `data` field, which the author cannot change, stays `dataset`. I recorded the code under `inputs` only.
3. `docs/archives/zenodo.md` does not mention throughput. A single stream ran at about 1.7 MB/s; I needed 16 parallel range requests, 32 gave HTTP 429, and one read of the zip index took 11 minutes. I added retries and range reads per member.
4. Editing only the entry README after the run invalidated the stamp and forced a full 19-minute re-run. The README is not read by the notebook.
5. Conclusions must be in the executed notebook but depend on the numbers, so a long notebook needs two full runs. I did a dev run first and wrote the conclusions from it.
6. Step 2's clock check assumes trial tables. I used the cluster preference with the design shifted by -6 to +6 volumes: it peaks at -0.5 to -1 volume and reverses at ±5.
7. The rule for `measured` covers several readings that match, not the case where none matches. For physical-clusters I recorded the reading with the most thresholds within tolerance and said so in the notes.

**(4) Runtime and failures**

The run took about 3 h (16:52 to 19:52 UTC). The notebook takes 19 to 39 minutes depending on Zenodo's speed and peaks at 6.5 to 7.1 GB. Problems along the way:
- EBRAINS 403 on every file.
- A Zenodo HTTP 500 while reading the zip index, after which I added retries.
- A first session registration that misaligned sub-07 (r = 0.43). I fixed it with bounded parameters and a search along the slab normal; it now reaches r = 0.80.

During development I briefly wrote one raw run to `$TMPDIR` and deleted it at once; after that only derived arrays were cached.

Files are in `entries/schneider-2019/`:
- reproduce_schneider_2019.ipynb
- mq.py
- README.md
- entry.yaml

The attempt record is `attempts/schneider-2019-01.yaml`.
