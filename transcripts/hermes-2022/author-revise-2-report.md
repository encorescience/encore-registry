The round-2 revision is finished. The full entry re-ran from a clean environment in 7.4 minutes, the checks give 0 errors, and nothing is committed.

## Outcomes
No outcome changed: 30 reproduced, 8 partially reproduced, 1 not reproduced, 2 blocked. The verifier agreed with 40 of 41.

- **Proposed change, `fig2de-csf-maximum`:** partially reproduced to not reproduced, for a third round.
  - The criterion needs both voxels. One meets it under reading (b) and none under reading (a).
  - When the heartbeats are drawn again, both voxels meet it in 36.7% of draws under (b) and 18.5% under (a).
  - The partial outcome rested on my own assumption, which the verifier rejected twice.
- **Now marked as resting on an assumption:**
  - `fig2fgh-arteries-early-minimum` and `fig9b-resting-ventricle-maximum`, as the verifier asked.
  - `fig9a-resting-insula-minimum`, which I added because it has the same limit as `fig9b`.

## Corrected
- **Conclusions, summary, README and record:** I corrected every sentence the verifier quoted as unsupported. The main ones:
  - The right insula is a tie.
  - The late maxima describe only 24% of the fitted subarachnoid voxels.
  - The sinus time in the group map is not told from zero.
  - The `fig2fgh` rows now name their reference.
- **Findings:** zero-filled samples affect four of the five resting-state averages, not three. I also corrected the findings on the mislabelled figures and on `bb09`.
- **Round-1 record:** I added the omitted reason for `fig6b-csf-separation` and a note on the cell numbers.

## Added
- **Outputs:** draw counts for each seed, the spread of the chance level in `fig5a`, medians for each scan, and a check of all six deposited MNI maps.
- **Plots:** I redrew or extended those the verifier criticised, added plots for both blocked claims, and looked at each one.

## Not done
- **Mislabelled figures:** the notebook shows which files are identical and that the EPS files are right. It does not show which PNG is wrong, because the entry's checks forbid reading images. I saw that by opening the files, and the finding says so.
- **Two README checks** made while preparing (image alignment and second-run slice times) are still not in the notebook. They are labelled that way, and no result rests on them.
- **The `fig2fgh` wording** is for a reader to decide. I added the verifier's view to the existing question and left the claim unchanged.
